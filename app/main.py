import logging
import os
import time

_t0 = time.perf_counter()

from fastapi import FastAPI, HTTPException, Query
from app import catalog

logging.basicConfig(level=logging.INFO, format="%(message)s")
log = logging.getLogger("catalog-api")

PRODUCTS, INDEX, CATEGORY_STATS, BUILD_MS = catalog.build()
STARTUP_MS = round((time.perf_counter() - _t0) * 1000)

log.info(
    "catalog ready: %d products, %d tokens, index build %d ms, startup %d ms",
    len(PRODUCTS),
    len(INDEX),
    BUILD_MS,
    STARTUP_MS,
)

app = FastAPI(title="catalog-api", version="1.0.0")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/version")
def version():
    return {
        "version": os.environ.get("APP_VERSION", "dev"),
        "revision": os.environ.get("K_REVISION", "local"),
        "startup_ms": STARTUP_MS,
    }


@app.get("/products/{product_id}")
def get_product(product_id: int):
    product = PRODUCTS.get(product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@app.get("/search")
def search(q: str = Query(..., min_length=2), limit: int = Query(20, le=100)):
    ids = None
    for tok in catalog.tokenize(q):
        hits = set(INDEX.get(tok, []))
        ids = hits if ids is None else ids & hits
    ids = sorted(ids or [])
    return {"query": q, "count": len(ids), "items": [PRODUCTS[i] for i in ids[:limit]]}


@app.get("/categories")
def categories():
    return CATEGORY_STATS
