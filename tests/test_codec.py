from test_assembler import ROOT, read_program
import unittest

from codec import encode


class FormatTests(unittest.TestCase):
    def test_reference_bytes(self):
        fields = read_program(ROOT / "examples/spec.json")
        self.assertEqual([encode(item).hex(" ") for item in fields], [
            "04 09 c0 2d 00", "0f 7d 20 43 17 00",
            "39 73 80 64 00", "37 5d e0 51 00",
        ])
