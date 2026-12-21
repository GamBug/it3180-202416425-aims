import unittest

from aims.cart import Cart, MAX_NUMBERS_ORDERED
from aims.dvd import DigitalVideoDisc


class CartTest(unittest.TestCase):
    def test_add_dvd_until_full(self):
        cart = Cart()
        for i in range(MAX_NUMBERS_ORDERED):
            self.assertTrue(cart.add_dvd(DigitalVideoDisc(f"DVD {i}", cost=1.0)))
        self.assertFalse(cart.add_dvd(DigitalVideoDisc("DVD 21", cost=1.0)))
        self.assertEqual(len(cart.items), MAX_NUMBERS_ORDERED)

    def test_total_cost(self):
        cart = Cart()
        cart.add_dvd(DigitalVideoDisc("The Lion King", cost=19.95))
        cart.add_dvd(DigitalVideoDisc("Star Wars", cost=24.95))
        cart.add_dvd(DigitalVideoDisc("Aladdin", cost=18.99))
        self.assertAlmostEqual(cart.total_cost(), 63.89)

    def test_total_cost_with_discount(self):
        cart = Cart()
        cart.add_dvd(DigitalVideoDisc("Discounted", cost=100.0))
        self.assertAlmostEqual(cart.total_cost_with_discount(20), 80.0)

    def test_discount_rejects_invalid_percent(self):
        cart = Cart()
        cart.add_dvd(DigitalVideoDisc("Discounted", cost=100.0))
        with self.assertRaises(ValueError):
            cart.total_cost_with_discount(150)

    def _cart_with_three_dvds(self):
        cart = Cart()
        cart.add_dvd(DigitalVideoDisc("Star Wars", cost=24.95))
        cart.add_dvd(DigitalVideoDisc("Aladdin", cost=18.99))
        cart.add_dvd(DigitalVideoDisc("The Lion King", cost=19.95))
        return cart

    def test_sort_by_title(self):
        cart = self._cart_with_three_dvds()
        titles = [dvd.title for dvd in cart.sort_by_title()]
        self.assertEqual(titles, ["Aladdin", "Star Wars", "The Lion King"])

    def test_sort_by_cost(self):
        cart = self._cart_with_three_dvds()
        titles = [dvd.title for dvd in cart.sort_by_cost()]
        self.assertEqual(titles, ["Star Wars", "The Lion King", "Aladdin"])


if __name__ == "__main__":
    unittest.main()
