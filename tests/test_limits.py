import unittest
from test_assembler import assemble


class LimitsTests(unittest.TestCase):
    def test_address_overflow(self):
        with self.assertRaisesRegex(ValueError, "строка 1"):
            assemble("m[65536] = 1")

    def test_maximum_constant(self):
        self.assertEqual(assemble("m[0] = 524287"), [(4, 0, 524287)])
