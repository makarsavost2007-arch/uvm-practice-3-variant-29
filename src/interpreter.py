"""Исполнить программу и выгрузить включительный диапазон памяти в JSON."""

import argparse
import json
from pathlib import Path
from paths import check_output

from isa import LOAD, READ, WRITE, NEG, WIDTHS, MEMORY_SIZE


def checked_address(value):
    if not 0 <= value < MEMORY_SIZE:
        raise ValueError(f"адрес за пределами памяти: {value}")
    return value


def instructions(code):
    pc = 0
    while pc < len(code):
        opcode = code[pc] & 31
        if opcode not in WIDTHS:
            raise ValueError(f"байт {pc}: неизвестный код {opcode}")
        widths = WIDTHS[opcode]
        end = pc + (sum(widths) + 7) // 8
        if end > len(code):
            raise ValueError(f"байт {pc}: неполная команда")
        word = int.from_bytes(code[pc:end], "little")
        fields = []
        for width in widths:
            fields.append(word & ((1 << width) - 1))
            word >>= width
        if word:
            raise ValueError(f"байт {pc}: ненулевые резервные биты")
        yield fields
        pc = end


def execute(code):
    memory = [0] * MEMORY_SIZE
    for opcode, b, c, *extra in instructions(code):
        if opcode == LOAD:
            memory[b] = c
        elif opcode == READ:
            memory[b] = memory[checked_address(memory[extra[0]] + c)]
        elif opcode == WRITE:
            memory[c] = memory[b]
        elif opcode == NEG:
            memory[c] = -memory[checked_address(memory[b])]
    return memory


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("dump", type=Path)
    parser.add_argument("start", type=int)
    parser.add_argument("end", type=int)
    args = parser.parse_args()
    try:
        check_output(args.binary, args.dump)
        start, end = map(checked_address, (args.start, args.end))
        if start > end:
            raise ValueError("начало диапазона больше конца")
        memory = execute(args.binary.read_bytes())
        dump = {i: memory[i] for i in range(start, end + 1)}
        args.dump.write_text(json.dumps(dump, indent=2) + "\n",
                             encoding="utf-8")
    except (ValueError, OSError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
