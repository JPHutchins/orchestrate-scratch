import unittest

from textkit import slugify, truncated_slug


class Slugify(unittest.TestCase):
    def test_a_space_becomes_a_hyphen(self) -> None:
        self.assertEqual(slugify("Hello World"), "hello-world")

    def test_a_run_of_separators_becomes_one_hyphen(self) -> None:
        self.assertEqual(slugify("a  b"), "a-b")


class TruncatedSlug(unittest.TestCase):
    def test_a_long_slug_is_cut_to_width_inside_a_word(self) -> None:
        self.assertEqual(truncated_slug("Hello World", 8), "hello-wo")

    def test_a_cut_slug_never_ends_in_a_hyphen(self) -> None:
        self.assertEqual(truncated_slug("Hello World", 6), "hello")

    def test_a_slug_of_exactly_width_characters_is_kept_whole(self) -> None:
        self.assertEqual(truncated_slug("Hello World", 11), "hello-world")

    def test_a_negative_width_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            truncated_slug("Hello World", -1)

    def test_a_width_of_zero_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            truncated_slug("Hello World", 0)

    def test_text_without_usable_characters_gives_an_empty_slug(self) -> None:
        self.assertEqual(truncated_slug("!!!", 5), "")


if __name__ == "__main__":
    unittest.main()
