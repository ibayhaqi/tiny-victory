"""Tests for the Tiny Victory entrypoint."""

import importlib.util
import os
import stat
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("main", ROOT / "main.py")
main = importlib.util.module_from_spec(spec)
spec.loader.exec_module(main)


class SentenceTest(unittest.TestCase):
    def test_sentence_within_limit(self):
        self.assertLessEqual(len(main.SENTENCE), main.MAX_CHARS)

    def test_sentence_is_one_sentence(self):
        self.assertEqual(main.SENTENCE.count("."), 1)
        self.assertTrue(main.SENTENCE.endswith("."))
        self.assertNotIn("\n", main.SENTENCE)

    def test_validate_accepts_sentence(self):
        main.validate(main.SENTENCE)

    def test_validate_rejects_long_sentence(self):
        with self.assertRaises(ValueError):
            main.validate("x" * (main.MAX_CHARS + 1) + ".")

    def test_output_file_is_deterministic_and_readable(self):
        outputs = []
        for _ in range(2):
            with tempfile.TemporaryDirectory() as tmp:
                os.environ["MAKEFUN_OUTPUT_DIR"] = tmp
                main.main()
                path = Path(tmp) / "output.txt"
                outputs.append(path.read_bytes())
                mode = stat.S_IMODE(path.stat().st_mode)
                self.assertEqual(mode, 0o644)
        self.assertEqual(outputs[0], outputs[1])
        self.assertEqual(outputs[0].decode("utf-8"), main.SENTENCE + "\n")


if __name__ == "__main__":
    unittest.main()
