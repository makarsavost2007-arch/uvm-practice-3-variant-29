"""Общие параметры формата команд УВМ."""

LOAD, READ, WRITE, NEG = 4, 15, 25, 23
WIDTHS = {
    LOAD: (5, 16, 19),
    READ: (5, 16, 9, 16),
    WRITE: (5, 16, 16),
    NEG: (5, 16, 16),
}
NAMES = "ABCD"
MEMORY_SIZE = 1 << 16
