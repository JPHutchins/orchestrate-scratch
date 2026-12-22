import unittest

from textkit import slugify, title_from_slug, truncated_slug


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


class TitleFromSlug(unittest.TestCase):
    def test_each_word_is_capitalised(self) -> None:
        self.assertEqual(title_from_slug("hello-world"), "Hello World")

    def test_a_letter_after_a_digit_stays_lowercase(self) -> None:
        self.assertEqual(title_from_slug("3d-model"), "3d Model")

    def test_an_empty_slug_gives_an_empty_title(self) -> None:
        self.assertEqual(title_from_slug(""), "")


if __name__ == "__main__":
    unittest.main()
