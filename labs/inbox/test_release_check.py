import unittest

from release_check import check


class ReleaseTests(unittest.TestCase):
    def test_versions(self):
        self.assertEqual(check(90, 4), ["too many missed invitations"])
        self.assertEqual(check(96, 8), ["review capacity exceeded"])
        self.assertEqual(len(check(94, 7)), 2)

    def test_limits(self):
        self.assertEqual(check(95, 5), [])
        self.assertEqual(check(96, 4), [])
        self.assertTrue(check(95, 6))
        self.assertTrue(check(94, 5))

    def test_possible_counts(self):
        for caught in range(101):
            for false_alerts in range(101):
                expected = caught >= 95 and false_alerts <= 100 - caught
                self.assertEqual(not check(caught, false_alerts), expected)
