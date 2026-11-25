"""KDP sales CSV import.

Auto-detects title, units sold, royalty, and date columns using common
KDP header spellings (case-insensitive, spaces/underscores/dashes
normalized). A book must be registered with `add-book` before its sales
can be imported.
"""

import csv

TITLE_KEYS = {"title", "book title", "book", "book name"}
UNITS_KEYS = {"units sold", "units_sold", "units-sold", "units", "units sold", "units sold", "unit sales"}
ROYALTY_KEYS = {
    "royalty",
    "royalties",
    "estimated royalty",
    "estimated royalties",
    "royalty amount",
    "royalties paid",
    "earnings",
    "payment",
}
DATE_KEYS = {"date", "order date", "period start", "period end", "period-end", "sale date"}


def _normalize(header):
    return header.strip().lower().replace("_", " ").replace("-", " ")


def _find_field(headers, keys):
    normed = [_normalize(h) for h in headers]
    for key in keys:
        for index, normalized in enumerate(normed):
            if normalized == key:
                return index
    return None


def _money(value):
    if value is None:
        return None
    text = str(value).strip()
    if text == "":
        return None
    text = text.replace("$", "").replace(",", "").replace(" ", "")
    try:
        return float(text)
    except ValueError:
        return None


def import_csv(path, book_title=None):
    """Import sales rows from a KDP-style CSV.

    When `book_title` is given, every row is attributed to that book.
    Otherwise each row's title column must match a registered book.
    Returns the number of rows imported.
    """
    from .storage import load_books, load_sales, save_sales

    books = load_books()
    sales = load_sales()
    added = 0

    with open(path, "r", newline="", encoding="utf-8-sig") as handle:
        reader = csv.reader(handle)
        headers = next(reader, None)
        if headers is None:
            return 0

        title_index = _find_field(headers, TITLE_KEYS)
        units_index = _find_field(headers, UNITS_KEYS)
        royalty_index = _find_field(headers, ROYALTY_KEYS)
        date_index = _find_field(headers, DATE_KEYS)

        if title_index is None or royalty_index is None:
            raise ValueError("CSV must contain at least a title column and a royalty column")

        for row in reader:
            if not row or all(cell.strip() == "" for cell in row):
                continue
            title = row[title_index].strip() if title_index is not None else None
            if book_title:
                title = book_title
            if title not in books:
                raise ValueError(
                    f"Book '{title}' is not registered. Add it first with: "
                    f"kdp-split add-book --title \"{title}\" --author Name:100"
                )
            royalty = _money(row[royalty_index]) if royalty_index is not None else None
            if royalty is None:
                continue
            units = _money(row[units_index]) if units_index is not None else None
            date = row[date_index].strip() if date_index is not None else ""
            sales.append(
                {
                    "date": date,
                    "title": title,
                    "units": units,
                    "royalty": royalty,
                    "source": path,
                }
            )
            added += 1

    save_sales(sales)
    return added
