import unittest

from textkit import slugify


class Slugify(unittest.TestCase):
    def test_a_space_becomes_a_hyphen(self) -> None:
        self.assertEqual(slugify("Hello World"), "hello-world")

    def test_a_run_of_separators_becomes_one_hyphen(self) -> None:
        self.assertEqual(slugify("a  b"), "a-b")


if __name__ == "__main__":
    unittest.main()
