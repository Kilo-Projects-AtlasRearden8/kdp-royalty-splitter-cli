# kdp-splitter

Local-first CLI that splits KDP (Kindle Direct Publishing) royalties among co-authors from sales CSVs, with per-person reports and CSV export.

Built and maintained by **Asdale Dynamics, LLC** (Indiana, formed October 2026) — beginner-friendly AI education, books, and practical tools for authors and small businesses. Companion tooling around *The Massive AI Manual* by Dylan Asdale (dylanasdale.github.io), where AI is explained "like a friend would": plain English, step by step, never condescending.

No API keys, no cloud, no accounts, no network access. Everything is stored in local JSON files under `kdp_data/` that you can back up, edit, or delete at any time.

## Install

```bash
python -m pip install .
```

Or run directly from the folder without installing:

```bash
python -m kdp_splitter.cli --help
```

## Usage

### 1. Register a book and its co-author split

```bash
kdp-split add-book --title "The Massive AI Manual" --author "Dylan Asdale:70" --author "Co-Author:30"
```

Author shares must sum to 100. Repeat `--author` for as many co-authors as needed.

### 2. Import a KDP sales CSV

```bash
kdp-split import-sales --file kdp_sales.csv --book "The Massive AI Manual"
```

The CLI auto-detects title, units sold, royalty, and date columns (common KDP spellings, case-insensitive). Without `--book`, each row's title column must match a registered book.

### 3. Per-person report

```bash
kdp-split report
kdp-split report --book "The Massive AI Manual"
kdp-split report --person "Dylan Asdale"
```

### 4. Export to CSV

```bash
kdp-split export --file royalties_report.csv --book "The Massive AI Manual"
```

### List registered books

```bash
kdp-split list-books
```

## Storage

- `kdp_data/books.json` — registered books and co-author splits
- `kdp_data/sales.json` — imported sales rows

Both are plain JSON. Back them up or edit them directly; the CLI rewrites them on each run.

## Tests

```bash
python -m unittest discover -s tests
```

Tests cover the split math (including cent-level rounding reconciliation) and the CLI entry point. No external dependencies required.

## License

MIT. Copyright (c) 2026 Asdale Dynamics, LLC.

Credit: Asdale Dynamics, LLC
