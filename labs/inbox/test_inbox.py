import unittest
from fractions import Fraction

from inbox import TOTAL, evaluate


class InboxTests(unittest.TestCase):
    def test_one_invitation(self):
        self.assertEqual(evaluate(1, 1, 10), {
            "tp": 1, "fp": 10, "fn": 0, "tn": 989, "alerts": 11,
            "accuracy": Fraction(99, 100), "precision": Fraction(1, 11), "recall": 1,
        })

    def test_silent_baseline(self):
        result = evaluate(1, 0, 0)
        self.assertEqual(result["accuracy"], Fraction(999, 1000))
        self.assertIsNone(result["precision"])
        self.assertEqual(result["recall"], 0)

    def test_some_alerts_all_wrong(self):
        self.assertEqual(evaluate(1, 0, 10)["precision"], 0)

    def test_one_hundred_invitations(self):
        self.assertEqual(evaluate(100, 90, 10), {
            "tp": 90, "fp": 10, "fn": 10, "tn": 890, "alerts": 100,
            "accuracy": Fraction(98, 100), "precision": Fraction(9, 10),
            "recall": Fraction(9, 10),
        })

    def test_slider_edges(self):
        for actual in (1, 100):
            for tp in (0, actual):
                for fp in (0, 100):
                    r = evaluate(actual, tp, fp)
                    self.assertEqual(r["tp"] + r["fn"], actual)
                    self.assertEqual(r["tn"] + r["fp"], TOTAL - actual)
                    self.assertEqual(r["alerts"], tp + fp)

    def test_invalid_counts(self):
        for counts in ((0, 0, 0), (101, 1, 0), (1, -1, 0),
                       (1, 2, 0), (2, 1, -1), (1, 1, 101)):
            with self.assertRaises(ValueError):
                evaluate(*counts)
        for counts in ((True, 1, 0), (1, 1.0, 0), (1, 1, "0")):
            with self.assertRaises(TypeError):
                evaluate(*counts)


if __name__ == "__main__":
    unittest.main()
