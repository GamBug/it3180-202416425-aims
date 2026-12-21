import unittest

from aims.dvd import DigitalVideoDisc
from aims.search import search_by_category, search_by_title


class SearchByCategoryTest(unittest.TestCase):
    def test_search_by_category(self):
        items = [
            DigitalVideoDisc("The Lion King", "Animation"),
            DigitalVideoDisc("Star Wars", "Science Fiction"),
            DigitalVideoDisc("Aladdin", "Animation"),
        ]
        titles = [dvd.title for dvd in search_by_category(items, "Animation")]
        self.assertEqual(titles, ["The Lion King", "Aladdin"])


class SearchByTitleTest(unittest.TestCase):
    def test_search_by_title_ignores_case(self):
        items = [DigitalVideoDisc("The Lion King"), DigitalVideoDisc("Aladdin")]
        titles = [dvd.title for dvd in search_by_title(items, "lion")]
        self.assertEqual(titles, ["The Lion King"])


if __name__ == "__main__":
    unittest.main()
