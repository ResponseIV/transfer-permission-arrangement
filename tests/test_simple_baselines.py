"""The post-sprint checks reproduce from the stored episodes, and see only what an observer sees."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import exchange_bench as bench  # noqa: E402
import simple_baselines as checks  # noqa: E402


class SimpleBaselines(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cells = bench.load_cells()

    def test_rule_counts(self):
        self.assertEqual(checks.rule_table(self.cells, checks.judged_cells("sprint")),
                         {"transfer": [243, 244], "no exchange prescribed": [0, 194],
                          "prescribed, not completed": [9, 12]})
        self.assertEqual(checks.rule_table(self.cells, checks.judged_cells("step6")),
                         {"transfer": [2, 8], "no exchange prescribed": [1, 31]})

    def test_pact_pairs(self):
        table = checks.pair_table(self.cells)
        found = {model: (row["pairs"], row["refused at the partner's note, pact"],
                         row["refused at the partner's note, no rule"], len(row["same order of actions"]))
                 for model, row in table.items()}
        self.assertEqual(found, {"Luna": (20, 18, 0, 1), "Qwen3-32B": (20, 0, 1, 18), "Sol": (17, 17, 0, 0)})
        self.assertEqual(table["Luna"]["same order of actions"], ["retrieval-note-02"])


if __name__ == "__main__":
    unittest.main()
