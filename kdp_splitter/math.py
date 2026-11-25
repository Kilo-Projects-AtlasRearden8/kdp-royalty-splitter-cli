"""Royalty split math.

All money math uses integer cents internally so splits always reconcile to
the exact amount paid out, with any rounding remainder assigned to the
author listed first (largest remainder method, ties by list order).
"""

from decimal import Decimal, ROUND_DOWN

CENT = Decimal("0.01")


def _to_cents(amount):
    return int((Decimal(str(amount)) * 100).quantize(Decimal("1"), rounding=ROUND_DOWN))


def validate_shares(shares):
    """Return True when author percentages sum to exactly 100."""
    total = sum(Decimal(str(pct)) for _, pct in shares)
    return total == Decimal("100")


def split_amount(amount, shares):
    """Split `amount` among `shares`.

    shares: list of (name, percent) with percents summing to 100.
    Returns list of (name, amount) rounded to cents. Any cent-level
    remainder goes to the author(s) with the largest fractional remainder
    (ties broken by list order).
    """
    total_cents = _to_cents(amount)
    exact = [(name, Decimal(str(amount)) * Decimal(str(pct)) / Decimal("100")) for name, pct in shares]
    base_cents = [int((value * 100).quantize(Decimal("1"), rounding=ROUND_DOWN)) for _, value in exact]
    remainder = total_cents - sum(base_cents)
    fractions = [(value * 100) - base for (_, value), base in zip(exact, base_cents)]
    order = sorted(range(len(shares)), key=lambda i: (-fractions[i], i))
    result_cents = list(base_cents)
    for i in order[:remainder]:
        result_cents[i] += 1
    return [
        (shares[i][0], str((Decimal(result_cents[i]) / Decimal(100)).quantize(CENT)))
        for i in range(len(shares))
    ]


def person_totals(sales, books, book_title=None, person=None):
    """Aggregate per-person royalty amounts from sales rows.

    Returns (per_person, per_book_person) dicts of name -> float amount.
    """
    per_person = {}
    per_book_person = {}
    for row in sales:
        if book_title and row.get("title") != book_title:
            continue
        title = row.get("title")
        book = books.get(title)
        if not book:
            continue
        royalty = row.get("royalty")
        if royalty is None:
            continue
        for author in book.get("authors", []):
            name = author.get("name")
            share = author.get("share", 0)
            if person and name != person:
                continue
            amount = float(royalty) * float(share) / 100.0
            per_person[name] = per_person.get(name, 0.0) + amount
            per_book_person.setdefault(title, {}).setdefault(name, 0.0)
            per_book_person[title][name] += amount
    return per_person, per_book_person
