import unittest

from textkit import slugify


class Slugify(unittest.TestCase):
    def test_a_space_becomes_a_hyphen(self) -> None:
        self.assertEqual(slugify("Hello World"), "hello-world")


if __name__ == "__main__":
    unittest.main()
