"""Examples plus a bounded comparison to an independent reference model."""

from itertools import product
import unittest

from two_seats import EXAMPLE, replay


class TwoSeatsTests(unittest.TestCase):
    def test_every_transition(self):
        self.assertEqual(list(replay(EXAMPLE)), [
            (("A",), ()), (("A", "B"), ()), (("A", "B"), ()),
            (("A", "B"), ("C",)), (("B", "C"), ()), (("B", "C"), ("A",)),
        ])

    def test_count_alone_misses_the_bug(self):
        good = list(replay(EXAMPLE))[4]
        bad = list(replay(EXAMPLE, count_every_tap=True))[4]
        self.assertEqual(len(good[0]), len(bad[0]))
        self.assertEqual(bad, (("B", "A"), ("C",)))
        self.assertNotEqual(good[0], bad[0])

    def test_late_retry_then_fresh_signup(self):
        events = EXAMPLE[:5] + (EXAMPLE[0], EXAMPLE[5])
        before, retry, fresh = list(replay(events))[-3:]
        self.assertEqual(before, retry)
        self.assertEqual(retry, (("B", "C"), ()))
        self.assertEqual(fresh, (("B", "C"), ("A",)))

    def test_old_cancellation_cannot_undo_a_fresh_signup(self):
        self.assertEqual(list(replay(EXAMPLE + (EXAMPLE[4],)))[-1],
                         (("B", "C"), ("A",)))

    def test_bad_events(self):
        for events in [
            (("e1", "+A"), ("e1", "-A")), (("", "+A"),), (("e1", "A"),),
        ]:
            with self.assertRaises(ValueError):
                list(replay(events))

    def test_all_six_action_traces_with_fresh_ids(self):
        # Reference: keep the arrival time of each active reader, then sort.
        for trace in product(("+A", "+B", "+C", "-A", "-B", "-C"), repeat=6):
            arrivals = {}
            snapshots = []
            for time, (sign, person) in enumerate(trace):
                if sign == "+":
                    arrivals.setdefault(person, time)
                else:
                    arrivals.pop(person, None)
                order = tuple(sorted(arrivals, key=arrivals.get))
                snapshots.append((order[:2], order[2:]))
            actual = list(replay((str(i), tap) for i, tap in enumerate(trace)))
            self.assertEqual(actual, snapshots, trace)


if __name__ == "__main__":
    unittest.main()
