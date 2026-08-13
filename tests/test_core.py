import unittest

from quote_machine import core, search, storage

QUOTES = [
    ("Текст первый", "Автор А"),
    ("Второй текст", None),
    ("Третий", "Автор Б"),
]


class ParseTest(unittest.TestCase):
    def test_with_author(self):
        self.assertEqual(core.parse_quote("Привет | Вася"), ("Привет", "Вася"))

    def test_without_author(self):
        self.assertEqual(core.parse_quote("Привет"), ("Привет", None))

    def test_empty_and_comment(self):
        self.assertIsNone(core.parse_quote(""))
        self.assertIsNone(core.parse_quote("# комментарий"))


class RandomTest(unittest.TestCase):
    def test_random_in_pool(self):
        for _ in range(30):
            self.assertIn(core.random_quote(QUOTES), QUOTES)

    def test_deterministic_with_seed(self):
        self.assertEqual(core.random_quote(QUOTES, seed=3),
                         core.random_quote(QUOTES, seed=3))

    def test_empty_raises(self):
        with self.assertRaises(ValueError):
            core.random_quote([])


class SearchTest(unittest.TestCase):
    def test_case_insensitive(self):
        self.assertEqual(len(search.search(QUOTES, "ТЕКСТ")), 2)

    def test_no_hits(self):
        self.assertEqual(search.search(QUOTES, "zzz"), [])

    def test_highlight_marks_match(self):
        text = search.highlight(QUOTES[0], "первый")
        self.assertIn("[первый]", text)


class StatsTest(unittest.TestCase):
    def test_counts(self):
        result = core.stats(QUOTES)
        self.assertEqual(result["total"], 3)
        self.assertEqual(result["with_author"], 2)


class StorageTest(unittest.TestCase):
    def test_save_load_roundtrip(self):
        import os
        import tempfile

        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "quotes.txt")
            storage.save(QUOTES, path)
            self.assertEqual(storage.load(path), QUOTES)

    def test_append_quote(self):
        import os
        import tempfile

        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "quotes.txt")
            storage.save([("a", None)], path)
            storage.append_quote("b", "Кто-то", path)
            self.assertEqual(storage.load(path), [("a", None), ("b", "Кто-то")])


if __name__ == "__main__":
    unittest.main()