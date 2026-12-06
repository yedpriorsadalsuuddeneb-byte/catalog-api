"""
WIP (contractor): pre-build the search index so the API doesn't rebuild it on every start.
Writes data/catalog.pkl with the products, the search index and the category stats.
TODO: load this file in the app instead of calling catalog.build() at startup, and run this script during the Docker build.
"""

import pickle
from pathlib import Path

from app import catalog


def main():
    by_id, index, stats, ms = catalog.build()
    out = Path("data/catalog.pkl")
    with out.open("wb") as f:
        pickle.dump(
            {"products": by_id, "index": index, "stats": stats},
            f,
            protocol=pickle.HIGHEST_PROTOCOL,
        )
    print(f"wrote {out} ({out.stat().st_size // 1024} KB) from {len(by_id)} products in {ms} ms")


if __name__ == "__main__":
    main()
