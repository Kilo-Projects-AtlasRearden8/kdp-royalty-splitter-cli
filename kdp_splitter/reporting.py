"""Reporting helpers built on top of storage and split math."""

from .math import person_totals
from .storage import load_books, load_sales


def aggregates(sales=None, books=None, book_title=None, person=None):
    sales = sales if sales is not None else load_sales()
    books = books if books is not None else load_books()
    return person_totals(sales, books, book_title=book_title, person=person)
