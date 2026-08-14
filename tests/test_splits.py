import json
import pathlib
import unittest


ROOT = pathlib.Path(__file__).resolve().parent.parent
SPLITS_FILE = ROOT / "splits" / "selected-views-62seqs.json"


class TestSplits(unittest.TestCase):
    def test_train_test_disjoint(self):
        data = json.loads(SPLITS_FILE.read_text())
        train = set(data["train"])
        test = set(data["test"])
        self.assertTrue(
            train.isdisjoint(test),
            msg=f"Overlapping sequences between train and test: {train & test}",
        )
        self.assertTrue(train <= set(data["seqs"]))
        self.assertTrue(test <= set(data["seqs"]))
