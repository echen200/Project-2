import unittest
from proj2 import parse_row, listlen, filter_rows, Node, Row

class TestStudent(unittest.TestCase):

    def make_row(self, country):
        return Row(country, 2000, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0)

    def test_parse_row(self):
        r = parse_row(["USA", "2000", "1", "2", "3", "4", "5", "6"])
        self.assertEqual(r.country, "USA")
        self.assertEqual(r.year, 2000)

    def test_listlen(self):
        n = Node(self.make_row("A"), Node(self.make_row("B"), None))
        self.assertEqual(listlen(n), 2)

    def test_filter_rows(self):
        n = Node(self.make_row("USA"),
            Node(self.make_row("Canada"),
            Node(self.make_row("USA"), None)))

        result = filter_rows(n, "country", "equal", "USA")
        self.assertEqual(listlen(result), 2)

if __name__ == "__main__":
    unittest.main()