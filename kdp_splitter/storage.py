"""Local JSON storage.

Everything lives in the local `kdp_data/` directory as plain JSON files:
`books.json` (registered books and co-author splits) and
`sales.json` (imported sales rows). No cloud, no keys, no accounts.
"""

import json
from pathlib import Path

DATA_DIR = Path("kdp_data")
BOOKS_FILE = DATA_DIR / "books.json"
SALES_FILE = DATA_DIR / "sales.json"


def ensure_dir():
    DATA_DIR.mkdir(parents=True, exist_ok=True)


def load_json(path, default):
    try:
        with open(path, "r", encoding="utf-8") as handle:
            return json.load(handle)
    except FileNotFoundError:
        return default


def save_json(path, data):
    ensure_dir()
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=2)
        handle.write("\n")


def load_books():
    return load_json(BOOKS_FILE, {})


def save_books(books):
    save_json(BOOKS_FILE, books)


def load_sales():
    return load_json(SALES_FILE, [])


def save_sales(rows):
    save_json(SALES_FILE, rows)
