"""Упаковка полей от младших битов к старшим."""

from isa import WIDTHS


def encode(fields):
    widths = WIDTHS[fields[0]]
    word = 0
    shift = 0
    for field, width in zip(fields, widths):
        word |= field << shift
        shift += width
    return word.to_bytes((shift + 7) // 8, "little")
