# catalog-api

Product catalog and search for the shop (60,000 synthetic products).

| Endpoint | Returns |
| :--- | :--- |
| `GET /health` | Service liveness status (`{"status": "ok"}`) |
| `GET /version` | App version, revision, and startup duration in milliseconds |
| `GET /products/{id}` | Single product record by integer ID (or `404` if not found) |
| `GET /search?q=` | Matching query string, total hit count, and matching product items |
| `GET /categories` | Per-category product count, average price, and in-stock count |

## Run locally

Generate the catalog data first if `data/products.csv` is not present:

```bash
python tools/make_catalog.py
```

Install dependencies and start the server:

```bash
pip install -r requirements.txt && uvicorn app.main:app --reload
```

Then open http://127.0.0.1:8000/docs
