"""Load the store CSVs into Postgres, then index them into OpenSearch.

Every run is a full sync: new products are added, changed ones updated, and products
that are no longer in the CSVs are removed from both Postgres and OpenSearch.
Exits with status 0 on success and 1 on any failure.
"""

import csv
import json
import logging
import os
import sys
import time
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
from pathlib import Path
from urllib.parse import quote

import psycopg
from opensearchpy import NotFoundError, OpenSearch, helpers

DATA_DIR = Path(os.environ.get("DATA_DIR", "/data"))
SCHEMA_FILE = Path(os.environ.get("SCHEMA_FILE", "/app/schema.sql"))
MAPPING_FILE = Path(os.environ.get("MAPPING_FILE", "/app/products_v1.json"))
DATABASE_URL = os.environ.get("DATABASE_URL", "postgresql://search:search@localhost:5432/products")
OPENSEARCH_URL = os.environ.get("OPENSEARCH_URL", "http://localhost:9200")
INDEX_NAME = os.environ.get("INDEX_NAME", "products_v1")
INDEX_ALIAS = os.environ.get("INDEX_ALIAS", "products")
IMAGE_BASE_URL = os.environ.get(
    "IMAGE_BASE_URL", "https://raw.githubusercontent.com/ALPHAMAN-0/BD_Products_CSV/main"
).rstrip("/")
WAIT_SECONDS = int(os.environ.get("WAIT_SECONDS", "180"))

# slug -> (folder in DATA_DIR, display name, website)
STORES = {
    "chaldal": ("chaldal-all", "Chaldal", "https://chaldal.com"),
    "shwapno": ("shwapno-all", "Shwapno", "https://www.shwapno.com"),
    "prince-bazar": ("prince-bazar-all", "Prince Bazar", "https://princebazarbd.com"),
    "arogga": ("arogga-all", "Arogga", "https://www.arogga.com"),
}
CSV_COLUMNS = ["name", "price", "image_path"]
CENT = Decimal("0.01")

log = logging.getLogger("indexer")


def read_products():
    """Return a list of (store, name, price, image_path, image_url) tuples from all store CSVs."""
    products, seen = [], set()
    for slug, (folder, _, _) in STORES.items():
        path = DATA_DIR / folder / "products.csv"
        with path.open(newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames != CSV_COLUMNS:
                raise ValueError(f"{path}: expected columns {CSV_COLUMNS}, found {reader.fieldnames}")
            count = skipped = 0
            for line, row in enumerate(reader, start=2):
                name, image_path = row["name"].strip(), row["image_path"].strip()
                try:
                    price = Decimal(row["price"]).quantize(CENT)
                except InvalidOperation:
                    price = None
                if not name or not image_path or price is None or price <= 0:
                    log.warning("%s line %d: skipped, missing name, picture or valid price", path, line)
                    skipped += 1
                    continue
                key = (slug, name, price, image_path)
                if key in seen:
                    skipped += 1
                    continue
                seen.add(key)
                image_url = f"{IMAGE_BASE_URL}/{folder}/{quote(image_path)}"
                products.append((*key, image_url))
                count += 1
        log.info("Read %s: %d products, %d skipped", path, count, skipped)
    return products


def wait_for(what, check):
    """Call check() until it succeeds or WAIT_SECONDS pass."""
    deadline = time.monotonic() + WAIT_SECONDS
    while True:
        try:
            return check()
        except Exception as exc:  # the service is still starting
            if time.monotonic() > deadline:
                raise RuntimeError(f"{what} not reachable after {WAIT_SECONDS}s: {exc}") from exc
            log.info("Waiting for %s: %s", what, str(exc)[:200])
            time.sleep(3)


def sync_postgres(products):
    """Make the products table match the CSVs. Returns all rows, joined with their store name."""
    conn = wait_for("Postgres", lambda: psycopg.connect(DATABASE_URL, connect_timeout=5, autocommit=True))
    with conn:
        conn.execute(SCHEMA_FILE.read_text())
        with conn.transaction(), conn.cursor() as cur:
            cur.executemany(
                "INSERT INTO stores (slug, name, website) VALUES (%s, %s, %s) "
                "ON CONFLICT (slug) DO UPDATE SET name = EXCLUDED.name, website = EXCLUDED.website",
                [(slug, name, site) for slug, (_, name, site) in STORES.items()],
            )
            cur.execute(
                "CREATE TEMP TABLE incoming (store TEXT, name TEXT, price NUMERIC(12, 2), "
                "image_path TEXT, image_url TEXT) ON COMMIT DROP"
            )
            with cur.copy("COPY incoming (store, name, price, image_path, image_url) FROM STDIN") as copy:
                for row in products:
                    copy.write_row(row)
            cur.execute(
                """
                INSERT INTO products (store, name, price, image_path, image_url)
                SELECT store, name, price, image_path, image_url FROM incoming
                ON CONFLICT ON CONSTRAINT products_natural_key DO UPDATE
                    SET image_url = EXCLUDED.image_url, updated_at = now()
                    WHERE products.image_url IS DISTINCT FROM EXCLUDED.image_url
                RETURNING (xmax = 0) AS inserted
                """
            )
            changes = [inserted for (inserted,) in cur.fetchall()]
            cur.execute(
                """
                DELETE FROM products p
                WHERE NOT EXISTS (
                    SELECT 1 FROM incoming i
                    WHERE (i.store, i.name, i.price, i.image_path) = (p.store, p.name, p.price, p.image_path)
                )
                """
            )
            removed = cur.rowcount
        log.info(
            "Postgres: %d added, %d updated, %d removed",
            sum(changes), len(changes) - sum(changes), removed,
        )
        rows = conn.execute(
            "SELECT p.id, p.store, s.name, p.name, p.price, p.currency, p.image_path, p.image_url "
            "FROM products p JOIN stores s ON s.slug = p.store ORDER BY p.id"
        ).fetchall()
    log.info("Postgres: %d products in total", len(rows))
    return rows


def sync_opensearch(rows):
    """Index every row into INDEX_NAME, drop documents from earlier runs, and point INDEX_ALIAS at it."""
    client = OpenSearch(OPENSEARCH_URL, timeout=120)

    def cluster_ready():
        status = client.cluster.health()["status"]
        if status == "red":
            raise RuntimeError("cluster status is red")

    wait_for("OpenSearch", cluster_ready)

    if not client.indices.exists(index=INDEX_NAME):
        client.indices.create(index=INDEX_NAME, body=json.loads(MAPPING_FILE.read_text()))
        log.info("OpenSearch: created index %s", INDEX_NAME)

    synced_at = datetime.now(timezone.utc).isoformat(timespec="milliseconds")
    actions = (
        {
            "_index": INDEX_NAME,
            "_id": str(pid),
            "_source": {
                "id": pid,
                "store": store,
                "store_name": store_name,
                "name": name,
                "price": float(price),
                "currency": currency,
                "image_path": image_path,
                "image_url": image_url,
                "synced_at": synced_at,
            },
        }
        for pid, store, store_name, name, price, currency, image_path, image_url in rows
    )
    indexed, errors = helpers.bulk(client, actions, chunk_size=2000, raise_on_error=False)
    if errors:
        for err in errors[:5]:
            log.error("OpenSearch bulk error: %s", err)
        raise RuntimeError(f"{len(errors)} documents failed to index")
    client.indices.refresh(index=INDEX_NAME)

    stale = client.delete_by_query(
        index=INDEX_NAME,
        body={"query": {"range": {"synced_at": {"lt": synced_at}}}},
        refresh=True,
        conflicts="proceed",
    )["deleted"]
    log.info("OpenSearch: %d indexed, %d removed", indexed, stale)

    try:
        current = set(client.indices.get_alias(name=INDEX_ALIAS))
    except NotFoundError:
        current = set()
    if current != {INDEX_NAME}:
        alias_actions = [{"remove": {"index": i, "alias": INDEX_ALIAS}} for i in current - {INDEX_NAME}]
        alias_actions.append({"add": {"index": INDEX_NAME, "alias": INDEX_ALIAS}})
        client.indices.update_aliases(body={"actions": alias_actions})
        log.info("OpenSearch: alias %s now points to %s", INDEX_ALIAS, INDEX_NAME)

    total = client.count(index=INDEX_NAME)["count"]
    if total != len(rows):
        raise RuntimeError(f"OpenSearch has {total} documents but Postgres has {len(rows)} products")
    log.info("OpenSearch: %d documents in %s (alias %s)", total, INDEX_NAME, INDEX_ALIAS)


def main():
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    logging.getLogger("opensearch").setLevel(logging.ERROR)  # retries while waiting are logged by wait_for
    started = time.monotonic()
    try:
        products = read_products()
        rows = sync_postgres(products)
        sync_opensearch(rows)
    except Exception:
        log.exception("Indexing failed")
        return 1
    log.info("Done in %.0fs", time.monotonic() - started)
    return 0


if __name__ == "__main__":
    sys.exit(main())
