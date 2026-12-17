"""Интерпретатор УВМ: выполняет программу и сохраняет дамп памяти."""

import argparse
import json
import sys
from pathlib import Path

from commands import (
    BITREVERSE,
    COMMAND_SIZE,
    CONST,
    MAX_OPERAND,
    READ,
    WRITE,
    decode,
)

MEMORY_SIZE = MAX_OPERAND + 1
WORD_BITS = 16


def bitreverse(value):
    """Записать биты числа в обратном порядке."""
    bits = f"{value:0{WORD_BITS}b}"
    return int(bits[::-1], 2)


class Machine:
    """Учебная виртуальная машина со стеком."""

    def __init__(self, code):
        """Загрузить машинный код в память команд."""
        if len(code) % COMMAND_SIZE:
            raise ValueError("двоичный файл содержит неполную команду")

        self.code = code
        self.memory = [0] * MEMORY_SIZE
        self.stack = []

    def pop(self):
        """Снять значение с вершины стека."""
        if not self.stack:
            raise ValueError("стек пуст")

        return self.stack.pop()

    def execute(self, fields):
        """Выполнить одну команду."""
        opcode = fields["A"]

        if opcode == CONST:
            self.stack.append(fields["B"])
        elif opcode == READ:
            self.stack.append(self.memory[fields["B"]])
        elif opcode == WRITE:
            self.memory[fields["B"]] = self.pop()
        elif opcode == BITREVERSE:
            self.stack.append(bitreverse(self.pop()))

    def run(self):
        """Выполнить все команды программы."""
        for address in range(0, len(self.code), COMMAND_SIZE):
            data = self.code[address:address + COMMAND_SIZE]

            try:
                self.execute(decode(data))
            except ValueError as error:
                raise ValueError(f"адрес команды {address}: {error}")


def parse_arguments():
    """Прочитать аргументы командной строки."""
    parser = argparse.ArgumentParser(description="Интерпретатор УВМ")

    parser.add_argument("binary", help="путь к двоичному файлу")
    parser.add_argument("dump", help="путь к файлу дампа (JSON)")
    parser.add_argument("range", help="диапазон адресов, например 100-108")

    return parser.parse_args()


def parse_range(text):
    """Получить начальный и конечный адреса дампа."""
    start, _, end = text.partition("-")

    if not start.isdecimal() or not end.isdecimal():
        raise ValueError("диапазон должен иметь вид 100-108")

    start, end = int(start), int(end)

    if not start <= end < MEMORY_SIZE:
        raise ValueError(
            f"адреса должны идти по возрастанию от 0 до {MAX_OPERAND}"
        )

    return start, end


def make_dump(memory, start, end):
    """Выбрать из памяти ячейки с адресами от start до end."""
    return {address: memory[address] for address in range(start, end + 1)}


def write_dump(path, dump):
    """Сохранить дамп памяти в формате JSON."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(dump, indent=4) + "\n", encoding="utf-8")


def main():
    """Запустить интерпретатор."""
    args = parse_arguments()

    try:
        start, end = parse_range(args.range)
        machine = Machine(Path(args.binary).read_bytes())
        machine.run()
        write_dump(args.dump, make_dump(machine.memory, start, end))
    except ValueError as error:
        sys.exit(f"Ошибка: {error}")
    except OSError as error:
        sys.exit(f"Ошибка: не удалось открыть файл {error.filename}")

    print("Дамп памяти сохранён в файл", args.dump)


if __name__ == "__main__":
    main()
