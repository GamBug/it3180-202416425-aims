import unittest

from aims.dvd import DigitalVideoDisc
from aims.search import search_by_title


class SearchByTitleTest(unittest.TestCase):
    def test_search_by_title_ignores_case(self):
        items = [DigitalVideoDisc("The Lion King"), DigitalVideoDisc("Aladdin")]
        titles = [dvd.title for dvd in search_by_title(items, "lion")]
        self.assertEqual(titles, ["The Lion King"])


if __name__ == "__main__":
    unittest.main()
