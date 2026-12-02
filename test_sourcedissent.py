import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sourcedissent


class SourceDissentTests(unittest.TestCase):
    def test_keeps_quoted_disagreement(self):
        kept = sourcedissent.dissent(
            ["The port is closed."],
            ["The notes say the port is open."],
            ["port is open"],
        )
        self.assertEqual(kept, ["The notes say the port is open."])

    def test_drops_unsourced_disagreement(self):
        kept = sourcedissent.dissent(
            ["The port is closed."],
            ["I disagree completely."],
            ["port is open"],
        )
        self.assertEqual(kept, [])

    def test_drops_echo_of_author(self):
        kept = sourcedissent.dissent(
            ["The port is open."],
            ["The port is open."],
            ["port is open"],
        )
        self.assertEqual(kept, [])

    def test_short_quotes_rejected(self):
        with self.assertRaises(ValueError):
            sourcedissent.dissent(["a"], ["b"], ["short"])

    def test_blank_critic_lines_ignored(self):
        kept = sourcedissent.dissent(["Claim one here."], ["  ", "Evidence: port is open today"], ["port is open"])
        self.assertEqual(len(kept), 1)


if __name__ == "__main__":
    unittest.main()
