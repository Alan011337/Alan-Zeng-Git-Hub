import subprocess
import sys
import unittest
from pathlib import Path

from replies import POST_A, POST_B, Counts, count_replies


class ReplyTests(unittest.TestCase):
    def test_two_posts(self):
        self.assertEqual(count_replies(POST_A), Counts(8, 3, 5, 3, 1))
        self.assertEqual(count_replies(POST_B), Counts(3, 0, 3, 3, 2))

    def test_empty_post(self):
        self.assertEqual(count_replies([]), Counts(0, 0, 0, 0, 0))

    def test_author_is_never_a_reader(self):
        self.assertEqual(count_replies([("author", "tried")]), Counts(1, 1, 0, 0, 0))

    def test_saved_then_tried_twice(self):
        messages = [("Jo", "saved"), ("Jo", "tried"), ("Jo", "tried")]
        self.assertEqual(count_replies(messages), Counts(3, 0, 3, 1, 1))

    def test_one_new_message_two_possible_outcomes(self):
        again = count_replies(POST_A + [("Yu", "tried")])
        first = count_replies(POST_A + [("An", "tried")])
        self.assertEqual(again, Counts(9, 3, 6, 3, 1))
        self.assertEqual(first, Counts(9, 3, 6, 3, 2))

    def test_cli(self):
        script = Path(__file__).with_name("replies.py")
        output = subprocess.check_output([sys.executable, str(script)], text=True)
        self.assertEqual(output.splitlines(), [
            "Post\ttotal\tauthor_replies\treader_replies\treaders\treaders_reporting",
            "A\t8\t3\t5\t3\t1",
            "B\t3\t0\t3\t3\t2",
        ])


if __name__ == "__main__":
    unittest.main()
