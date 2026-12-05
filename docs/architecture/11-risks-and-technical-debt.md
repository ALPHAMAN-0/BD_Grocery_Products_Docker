# 11. Risks and Technical Debt

| ID | Risk or debt | Evidence | Suggested mitigation |
|----|--------------|----------|----------------------|
| R-01 | Data is not pinned by default. The build downloads CSV files from the `main` branch, with no checksum | `indexer/Dockerfile` (`DATA_REF` defaults to `main`, `ADD` from a URL) | Set a commit or tag as the default `DATA_REF`. Check a checksum in the Dockerfile |
| R-02 | Stores can differ. Postgres is committed before OpenSearch is written | `indexer/indexer.py` (`sync_postgres` commits, then `sync_opensearch` runs) | Rerun the indexer, as the README describes. A failed run exits with status 1. Consider one sync path that commits both stores together |
| R-03 | Base images are not pinned by digest. The compose file uses `latest` for the indexer image | `indexer/Dockerfile` (`python:3.14-slim`), `docker-compose.yml` (the indexer image tag is `latest`) | Pin image digests. Rebuild with a known tag |
| R-04 | Picture links depend on the BD_Products_CSV repository staying at its current path | `indexer/indexer.py` (`IMAGE_BASE_URL`) | Mirror the pictures, or keep the URL setting in one place |
| R-05 | Mounting a local copy of the CSV files keeps the picture links on the GitHub `main` branch (inferred from the code) | `README.md` (mount example), `indexer/indexer.py` | Set `IMAGE_BASE_URL` with the mount. Document it next to the mount command |
| R-06 | Prices go stale. They are a November 2026 snapshot | `README.md` (data source) | Rebuild from a newer data version on a schedule |
| R-07 | OpenSearch has no login. The Postgres password is a documented default | `docker-compose.yml`, `.env.example`, `README.md` | Keep the loopback binding. Never expose the ports to a network |
| R-08 | No automated tests. The README claims (run time, zero changes on a second run) are not checked | Repository file list | Add tests for `read_products` and a run against test services |
| R-09 | Sync compares all rows on every run and deletes by a full scan. Fine for 42,191 rows, but it grows with the data | `indexer/indexer.py` (`DELETE` with `NOT EXISTS`, `delete_by_query`) | Measure run time when the data grows. Consider incremental sync |
| R-10 | The docstring says changed rows are updated. A price or picture-path change in fact removes the old row and adds a new one. Only the picture URL is updated in place | `indexer/indexer.py` (`ON CONFLICT` clause and docstring) | Correct the docstring, or change the key |
| R-11 | Use is limited to personal and research use. Names, prices and pictures belong to the stores and brands | `README.md` (terms) | Keep the terms notice. Check before any public use |
