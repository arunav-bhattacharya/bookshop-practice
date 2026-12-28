"""The cart: the price of more than one book."""
import prices


def total(books):
    return sum(prices.to_pay(book) for book in books)
