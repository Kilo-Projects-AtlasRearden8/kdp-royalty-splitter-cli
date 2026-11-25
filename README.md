# kdp-splitter

Split KDP royalties among co-authors from sales CSVs — per-person reports and CSV export, all stored locally.

Built and maintained by **Asdale Dynamics, LLC** (Indiana, formed October 2026) — beginner-friendly AI education, books, and practical tools for authors and small businesses. Companion tooling around *The Massive AI Manual* by Dylan Asdale (dylanasdale.github.io), where AI is explained "like a friend would": plain English, step by step, never condescending.

This is a local-first tool. No API keys, no cloud, no accounts, no network access. Everything lives in plain JSON files under `kdp_data/` that you can back up, edit, or delete whenever you like. Your data stays yours.

## Install

```bash
python -m pip install .
```

Or run straight from the folder without installing:

```bash
python -m kdp_splitter.cli --help
```

## Usage

### 1. Register a book and its co-author split

Tell `kdp-split` who wrote the book and how to divide the royalties. Shares must add up to 100. Repeat `--author` for each co-author.

```bash
kdp-split add-book --title "The Massive AI Manual" --author "Dylan Asdale:70" --author "Co-Author:30"
```

### 2. Import a KDP sales CSV

```bash
kdp-split import-sales --file kdp_sales.csv --book "The Massive AI Manual"
```

The CLI auto-detects the title, units sold, royalty, and date columns (common KDP spellings, case-insensitive). If you don't pass `--book`, each row's title column must match a registered book.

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
