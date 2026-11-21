# syntax=docker/dockerfile:1

# Build from the repository root:
#   docker build -f indexer/Dockerfile -t siam001/bd-products-indexer .
# (docker compose build does this for you.)

FROM python:3.14-slim

# Which version of the BD_Products_CSV data to bake in: a branch, tag or commit.
ARG DATA_REF=main
ARG DATA_URL=https://raw.githubusercontent.com/ALPHAMAN-0/BD_Products_CSV/${DATA_REF}

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    IMAGE_BASE_URL=${DATA_URL}

WORKDIR /app

COPY indexer/requirements.txt .
RUN pip install -r requirements.txt

# Only the four CSVs (about 4 MB) go into the image. The pictures stay on GitHub, and the index links to them.
ADD --chmod=644 ${DATA_URL}/chaldal-all/products.csv /data/chaldal-all/products.csv
ADD --chmod=644 ${DATA_URL}/shwapno-all/products.csv /data/shwapno-all/products.csv
ADD --chmod=644 ${DATA_URL}/prince-bazar-all/products.csv /data/prince-bazar-all/products.csv
ADD --chmod=644 ${DATA_URL}/arogga-all/products.csv /data/arogga-all/products.csv

COPY db/schema.sql opensearch/products_v1.json ./
COPY indexer/indexer.py .

# ADD --chmod also sets the folders it creates to 644, so make them enterable again.
RUN find /data -type d -exec chmod 755 {} + \
 && useradd --no-create-home --uid 10001 --shell /usr/sbin/nologin indexer
USER indexer

LABEL org.opencontainers.image.title="bd-products-indexer" \
      org.opencontainers.image.description="Loads 42,000+ Bangladeshi grocery and pharmacy products (name, price, picture) into Postgres and OpenSearch" \
      org.opencontainers.image.source="https://github.com/ALPHAMAN-0/BD_Grocery_Products_Docker"

CMD ["python", "indexer.py"]
