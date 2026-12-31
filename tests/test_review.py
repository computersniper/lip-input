import unittest
from unittest.mock import Mock
from lipinput.contracts import Candidate
from lipinput.review import Review, shortlist

ITEMS = tuple(Candidate(k, k, -i) for i, k in enumerate("甲乙丙丁"))


class ReviewTests(unittest.TestCase):
    def test_explicit_once(self):
        r = Review(ITEMS)
        with self.assertRaises(RuntimeError):
            r.confirm()
        r.highlight(1)
        self.assertEqual(r.confirm(), "乙")
        with self.assertRaises(RuntimeError):
            r.confirm()

    def test_cancel_or_lost_tracking(self):
        for close in (True, False):
            r = Review(ITEMS)
            r.highlight(0)
            r.cancel() if close else r.highlight(None)
            with self.assertRaises(RuntimeError):
                r.confirm()

    def test_empty(self):
        self.assertTrue(Review(()).closed)

    def test_rank_before_cut(self):
        ranker = Mock()
        ranker.order.return_value = tuple("丁丙乙甲")
        self.assertEqual(shortlist(ITEMS, ranker=ranker), ITEMS[:0:-1])

    def test_fallback(self):
        ranker = Mock()
        for order in ("甲乙", "甲乙丙戊", "甲甲乙丙"):
            ranker.order.return_value = tuple(order)
            self.assertEqual(shortlist(ITEMS, ranker=ranker), ITEMS[:3])
        ranker.order.side_effect = TimeoutError
        self.assertEqual(shortlist(ITEMS, ranker=ranker), ITEMS[:3])

    def test_invalid_index_clears_selection(self):
        r = Review(ITEMS)
        r.highlight(0)
        with self.assertRaises(IndexError):
            r.highlight(-1)
        with self.assertRaises(RuntimeError):
            r.confirm()
