import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from assembler import read_program


class ParserTests(unittest.TestCase):
    def test_spec_fields(self):
        source = ROOT / "examples/spec.json"
        self.assertEqual(read_program(source), [
            (4, 72, 366), (15, 1000, 25, 93),
            (25, 921, 804), (23, 745, 655),
        ])

