"""Regression tests for the CLI's documented JSONL edge output."""
import json
import subprocess
import sys
import unittest
from pathlib import Path


class TestJsonlOutput(unittest.TestCase):
    def romanize(self, text, mode):
        return subprocess.run(
            [sys.executable, '-m', 'uroman', '-f', mode, '--silent'],
            cwd=Path(__file__).resolve().parent.parent,
            input=text, capture_output=True, encoding='utf-8', check=True,
        ).stdout.splitlines()

    def test_multiple_edges_are_json_arrays(self):
        for mode in ('edges', 'alts', 'lattice'):
            with self.subTest(mode=mode):
                output = self.romanize('abc\n::lcode urd سلام\n', mode)
                self.assertEqual(len(output), 2)
                plain, prefixed = [json.loads(line) for line in output]
                self.assertGreaterEqual(len(plain), 2)
                self.assertEqual(prefixed[0], [0, 0, '', 'lcode: urd'])
                self.assertTrue(all(len(edge) == 4 for edge in plain + prefixed))

    def test_string_output_is_unchanged(self):
        self.assertEqual(self.romanize('abc\n', 'str'), ['abc'])
