import unittest
import prices


class Prices(unittest.TestCase):
    def test_discount(self):
        right = 20 * (1 - prices.DISCOUNT)
        self.assertEqual(prices.price_to_pay(20), right)

    def test_book_of_20_euros(self):
        self.assertEqual(prices.price_to_pay(20), 19)
