import unittest

from aims.dvd import DigitalVideoDisc
from aims.search import search_by_category


class SearchByCategoryTest(unittest.TestCase):
    def test_search_by_category(self):
        items = [
            DigitalVideoDisc("The Lion King", "Animation"),
            DigitalVideoDisc("Star Wars", "Science Fiction"),
            DigitalVideoDisc("Aladdin", "Animation"),
        ]
        titles = [dvd.title for dvd in search_by_category(items, "Animation")]
        self.assertEqual(titles, ["The Lion King", "Aladdin"])


if __name__ == "__main__":
    unittest.main()
