"""Ассемблер алгебраического языка варианта 29."""

import argparse
import re
from pathlib import Path

from codec import encode
from isa import LOAD, NEG, READ, WRITE, WIDTHS

CELL = r"m\[(\d+)\]"
RULES = (
    (LOAD, CELL + r"=(\d+)", (1, 2)),
    (READ, CELL + r"=m\[" + CELL + r"\+(\d+)\]", (1, 3, 2)),
    (WRITE, CELL + "=" + CELL, (2, 1)),
    (NEG, CELL + r"=-m\[" + CELL + r"\]", (2, 1)),
)


def parse(line):
    """Вернуть поля инструкции в порядке A, B, C, D."""
    for opcode, pattern, groups in RULES:
        spaced = re.sub(r"(\\[+\[\]]|=|-)", r"\\s*\1\\s*", pattern)
        match = re.fullmatch(spaced, line.strip(), re.ASCII)
        if match:
            fields = (opcode,) + tuple(int(match[g]) for g in groups)
            for value, width in zip(fields, WIDTHS[opcode]):
                if value >= 1 << width:
                    raise ValueError(f"значение {value} вне поля {width} бит")
            return fields
    raise ValueError("неизвестная форма инструкции")


def assemble(source):
    """Разобрать непустые строки, указав номер строки при ошибке."""
    result = []
    for number, line in enumerate(source.splitlines(), 1):
        code = line.partition("#")[0].strip()
        if code:
            try:
                result.append(parse(code))
            except ValueError as error:
                raise ValueError(f"строка {number}: {error}") from error
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("binary", type=Path)
    parser.add_argument("--test", action="store_true")
    args = parser.parse_args()
    try:
        program = assemble(args.source.read_text(encoding="utf-8"))
        chunks = [encode(fields) for fields in program]
        args.binary.write_bytes(b"".join(chunks))
        print(f"Команд: {len(chunks)}")
        if args.test:
            for chunk in chunks:
                print(", ".join(f"0x{byte:02X}" for byte in chunk))
    except (ValueError, OSError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
