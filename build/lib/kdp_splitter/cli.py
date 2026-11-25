"""Command line interface for the KDP royalty splitter.

Local-first: all data stays in `kdp_data/` as JSON. No API keys, no cloud,
no network access required.
"""

import argparse
import csv
import sys

from .csv_import import import_csv
from .math import split_amount, validate_shares
from .reporting import aggregates
from .storage import load_books, save_books


def _fmt(amount):
    return f"{float(amount):.2f}"


def cmd_add_book(args):
    shares = []
    for item in args.author:
        if ":" not in item:
            print(f"Error: author entry '{item}' must be Name:Percent", file=sys.stderr)
            return 2
        name, pct_text = item.rsplit(":", 1)
        try:
            pct = float(pct_text)
        except ValueError:
            print(f"Error: invalid percent '{pct_text}' for author '{name.strip()}'", file=sys.stderr)
            return 2
        shares.append((name.strip(), pct))
    if not shares:
        print("Error: at least one author is required", file=sys.stderr)
        return 2
    if not validate_shares(shares):
        total = sum(pct for _, pct in shares)
        print(f"Error: author shares must sum to 100, got {total:g}", file=sys.stderr)
        return 2
    books = load_books()
    books[args.title] = {
        "title": args.title,
        "authors": [{"name": name, "share": pct} for name, pct in shares],
    }
    save_books(books)
    print(f"Added book '{args.title}' with {len(shares)} author(s):")
    for name, pct in shares:
        print(f"  {name}: {pct:g}%")
    return 0


def cmd_import_sales(args):
    try:
        added = import_csv(args.file, book_title=args.book)
    except FileNotFoundError:
        print(f"Error: file not found: {args.file}", file=sys.stderr)
        return 2
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    print(f"Imported {added} sale(s) from {args.file}.")
    return 0


def cmd_report(args):
    per_person, per_book_person = aggregates(book_title=args.book, person=args.person)
    if args.book:
        rows = per_book_person.get(args.book, {})
        if not rows:
            print(f"No sales found for '{args.book}'.")
            return 0
        print(f"Royalties for '{args.book}':")
        for name in sorted(rows):
            print(f"  {name}: {_fmt(rows[name])}")
    else:
        if not per_person:
            print("No royalties to report.")
            return 0
        print("Royalties per person:")
        for name in sorted(per_person):
            print(f"  {name}: {_fmt(per_person[name])}")
    return 0


def cmd_export(args):
    per_person, per_book_person = aggregates(book_title=args.book)
    with open(args.file, "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        if args.book:
            writer.writerow(["book", "author", "royalty"])
            for name in sorted(per_book_person.get(args.book, {})):
                writer.writerow([args.book, name, _fmt(per_book_person[args.book][name])])
        else:
            writer.writerow(["author", "royalty"])
            for name in sorted(per_person):
                writer.writerow([name, _fmt(per_person[name])])
    print(f"Exported report to {args.file}.")
    return 0


def cmd_list_books(args):
    books = load_books()
    if not books:
        print("No books registered yet.")
        return 0
    print("Registered books:")
    for title in sorted(books):
        data = books[title]
        authors = ", ".join(
            f"{author.get('name')} ({author.get('share', 0):g}%)" for author in data.get("authors", [])
        )
        print(f"  {title}: {authors}")
    return 0


def build_parser():
    parser = argparse.ArgumentParser(
        prog="kdp-split",
        description=(
            "Split KDP royalties among co-authors from sales CSVs. "
            "Local JSON storage, per-person reports, CSV export. No keys."
        ),
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("add-book", help="Register a book and its co-author royalty split")
    p.add_argument("--title", required=True, help="Book title")
    p.add_argument(
        "--author",
        action="append",
        required=True,
        help="Co-author as Name:Percent (repeatable, shares must sum to 100)",
    )
    p.set_defaults(func=cmd_add_book)

    p = sub.add_parser("import-sales", help="Import a KDP sales CSV file")
    p.add_argument("--file", required=True, help="Path to the sales CSV")
    p.add_argument(
        "--book",
        help="Book title to attribute all rows to (otherwise matched from the CSV)",
    )
    p.set_defaults(func=cmd_import_sales)

    p = sub.add_parser("report", help="Show per-person royalty totals")
    p.add_argument("--book", help="Limit report to one book")
    p.add_argument("--person", help="Limit report to one author")
    p.set_defaults(func=cmd_report)

    p = sub.add_parser("export", help="Export the report to CSV")
    p.add_argument("--file", required=True, help="Output CSV path")
    p.add_argument("--book", help="Limit export to one book")
    p.set_defaults(func=cmd_export)

    p = sub.add_parser("list-books", help="List registered books and co-author splits")
    p.set_defaults(func=cmd_list_books)

    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
