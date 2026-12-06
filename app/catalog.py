import re
import time
from collections import defaultdict
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
TOKEN = re.compile(r"[a-z0-9]+")


def tokenize(text):
    return TOKEN.findall(str(text).lower())


def build():
    import pandas as pd
    started = time.perf_counter()
    df = pd.read_csv(DATA_DIR / "products.csv")
    products = df.to_dict(orient="records")
    by_id = {p["id"]: p for p in products}

    raw_index = defaultdict(set)
    for p in products:
        pid = p["id"]
        for field in ("name", "brand", "category", "description", "sku"):
            for token in tokenize(p[field]):
                raw_index[token].add(pid)
    index = {token: sorted(ids) for token, ids in raw_index.items()}

    stats = (
        df.groupby("category")
        .agg(
            products=("id", "count"),
            avg_price=("price", "mean"),
            in_stock=("stock", lambda s: int((s > 0).sum())),
        )
        .round(2)
        .reset_index()
        .to_dict(orient="records")
    )

    elapsed_ms = round((time.perf_counter() - started) * 1000)
    return by_id, index, stats, elapsed_ms

def load():
    import pickle
    started = time.perf_counter()
    with open(DATA_DIR / "catalog.pkl", "rb") as f:
        data = pickle.load(f)
    elapsed_ms = round((time.perf_counter() - started) * 1000)
    return data["products"], data["index"], data["stats"], elapsed_ms