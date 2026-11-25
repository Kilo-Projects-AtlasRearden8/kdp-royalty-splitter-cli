# STATUS — kdp-splitter

## What was built

Local-first Python CLI (`kdp-split` / `python3 -m kdp_splitter.cli`) that splits KDP (Kindle Direct Publishing) royalties among co-authors from sales CSVs, with per-person reports and CSV export.

Commands:
- `add-book --title TITLE --author Name:Pct` — register a book and its co-author royalty split (shares must sum to 100; repeatable `--author`)
- `import-sales --file sales.csv [--book TITLE]` — import a KDP-style sales CSV; auto-detects title, units sold, royalty, and date columns (common KDP spellings, case-insensitive)
- `report [--book TITLE] [--person NAME]` — per-person royalty totals
- `export --file out.csv [--book TITLE]` — write the report to CSV
- `list-books` — list registered books and splits

Storage: local JSON only, under `kdp_data/` (`books.json`, `sales.json`). No API keys, no cloud, no accounts, no network access. Data can be backed up, edited, or deleted directly.

Package: `pyproject.toml` with a `kdp-split` console script entry point, zero external dependencies, Python 3.8+.

Tests: `tests/` with `unittest` — split math (even/uneven splits, cent-level largest-remainder rounding, reconciliation to total, share validation) plus CLI smoke tests.

Third-party: none. Built for Dylan Asdale / Asdale Dynamics, LLC — beginner-friendly AI education, books, and practical author tools; companion to *The Massive AI Manual* (dylanasdale.github.io).

## How to run

```bash
# Install
python3 -m pip install .                 # offline: pip install --no-build-isolation .

# Or run straight from the folder
python3 -m kdp_splitter.cli --help

# Example workflow
kdp-split add-book --title "The Massive AI Manual" --author "Dylan Asdale:70" --author "Co-Author:30"
kdp-split import-sales --file kdp_sales.csv --book "The Massive AI Manual"
kdp-split report
kdp-split export --file royalties_report.csv
kdp-split list-books
```

Tests:
```bash
python3 -m unittest discover -s tests
```

## Verification results (2026-11-25)

- `python3 -m unittest discover -s tests -v`: 11/11 tests OK.
- `python3 -m pip install --no-build-isolation .` into an isolated venv: installs successfully; `kdp-split` console script works (`--help`, `list-books`).
- Manual end-to-end: registered 2 books, imported 4 sales rows from a KDP-style CSV, per-person report (Dylan Asdale 8.21, Co-Author 4.52), per-book report, per-person filter, CSV export, `list-books`, and rejection of shares not summing to 100 (exit code 2) — all verified.
- Split math reconciles to the exact total (cent-level largest-remainder rounding; ties go to the earliest-listed author).
- `LICENSE` copyright line is exactly `Copyright (c) 2026 Asdale Dynamics, LLC`; README credits Asdale Dynamics, LLC.

## Known gaps

- Column auto-detection covers common KDP header spellings only; unusual headers require updating the key sets in `kdp_splitter/csv_import.py`.
- Amounts are stored and displayed as plain numbers (2-decimal formatting); no multi-currency support.
- No edit/delete commands for books or sales rows — edit `kdp_data/*.json` directly.
- Tests cover math and CLI help; no subprocess end-to-end import/report tests yet.
- Not published, no remote repository, no GitHub workflows, no secrets or personal data anywhere in the repo.
