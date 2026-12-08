from test_assembler import ROOT, read_program
import unittest

from codec import encode
from interpreter import execute


def example(name):
    fields = read_program(ROOT / "examples" / (name + ".json"))
    return execute(b"".join(map(encode, fields)))


class ExecutionTests(unittest.TestCase):
    def test_copy(self):
        memory = example("copy")
        self.assertEqual(memory[10:13], [7, 0, 42])
        self.assertEqual(memory[20:23], memory[10:13])

    def test_bad_binary(self):
        for code in (b"\xff", b"\x04", bytes.fromhex("19 00 00 00 80")):
            with self.subTest(code=code), self.assertRaises(ValueError):
                execute(code)

    def test_negate_twice(self):
        self.assertEqual(example("negate")[40:43], [7, -7, 7])

    def test_vectors(self):
        cases = {
            "vector1": [-1, -2, -3, -4, -5],
            "vector2": [8, 0, -13, 21, -34],
            "vector3": [-524287, -1, 0, -1, -524287],
        }
        for name, expected in cases.items():
            with self.subTest(name=name):
                self.assertEqual(example(name)[100:105], expected)
