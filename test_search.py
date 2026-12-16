import unittest
from search import Search, normalize


class SearchTest(unittest.TestCase):
    def setUp(self):
        self.engine = Search()

    def test_accents(self):
        self.assertEqual(normalize("ĐỌC SÁCH!"), "doc sach")
        self.assertEqual(self.engine.find("dat phong hoc nhom")[0]["id"], "room")

    def test_rejection(self):
        for text in ("", "?", "dự báo thời tiết", "xyz"):
            self.assertIsNone(self.engine.find(text)[0])

    def test_exact_questions(self):
        for entry in self.engine.faq:
            match, score = self.engine.find(entry["question"])
            self.assertEqual(match, entry)
            self.assertAlmostEqual(score, 1)
