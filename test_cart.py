import unittest
import cart


class Cart(unittest.TestCase):
    def test_two_books(self):
        self.assertEqual(cart.total([20, 10]), 28.5)
