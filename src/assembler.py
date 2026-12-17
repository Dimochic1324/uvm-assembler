"""Ассемблер УВМ: переводит программу на YAML в машинный код."""

import argparse
import sys
from pathlib import Path

import yaml

from commands import MAX_OPERAND, OPCODES, WITHOUT_OPERAND, encode

KEYS_IN_COMMAND = 1


def parse_arguments():
    """Прочитать аргументы командной строки."""
    parser = argparse.ArgumentParser(description="Ассемблер УВМ")

    parser.add_argument("source", help="путь к тексту программы (YAML)")
    parser.add_argument("output", help="путь к двоичному файлу-результату")
    parser.add_argument(
        "--test",
        action="store_true",
        help="режим тестирования"
    )

    return parser.parse_args()


def read_source(path):
    """Прочитать YAML-файл и вернуть список команд."""
    with open(path, "rb") as file:
        try:
            program = yaml.safe_load(file)
        except yaml.YAMLError:
            raise ValueError(f"файл не является корректным YAML: {path}")

    if not isinstance(program, list):
        raise ValueError("программа должна быть списком команд")

    return program


def split_command(command):
    """Разделить команду на мнемонику и операнд."""
    if isinstance(command, str):
        return command, None

    if isinstance(command, dict) and len(command) == KEYS_IN_COMMAND:
        return list(command.items())[0]

    raise ValueError(f"неверная запись команды: {command}")


def check_operand(name, operand):
    """Проверить, что операнд помещается в поле B."""
    if operand is None:
        raise ValueError(f"{name}: не указан операнд")

    if type(operand) is not int:
        raise ValueError(f"{name}: операнд должен быть целым числом")

    if not 0 <= operand <= MAX_OPERAND:
        raise ValueError(
            f"{name}: операнд должен быть от 0 до {MAX_OPERAND}"
        )


def translate_command(command):
    """Перевести одну команду в словарь с полями A и B."""
    name, operand = split_command(command)

    if name not in OPCODES:
        raise ValueError(f"неизвестная команда: {name}")

    opcode = OPCODES[name]

    if opcode in WITHOUT_OPERAND:
        if operand is not None:
            raise ValueError(f"{name}: операнд не нужен")
        return {"A": opcode}

    check_operand(name, operand)
    return {"A": opcode, "B": operand}


def translate(program):
    """Перевести программу в промежуточное представление."""
    result = []

    for number, command in enumerate(program, start=1):
        try:
            result.append(translate_command(command))
        except ValueError as error:
            raise ValueError(f"команда {number}: {error}")

    return result


def assemble(program):
    """Перевести промежуточное представление в машинный код."""
    return b"".join(encode(fields) for fields in program)


def format_bytes(data):
    """Записать байты так же, как в спецификации УВМ."""
    return ", ".join(f"0x{byte:02X}" for byte in data)


def write_binary(path, code):
    """Сохранить машинный код в двоичный файл."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(code)


def main():
    """Запустить ассемблер."""
    args = parse_arguments()

    try:
        program = translate(read_source(args.source))
        code = assemble(program)
        write_binary(args.output, code)
    except ValueError as error:
        sys.exit(f"Ошибка: {error}")
    except OSError as error:
        sys.exit(f"Ошибка: не удалось открыть файл {error.filename}")

    print("Размер двоичного файла:", len(code), "байт")

    if args.test:
        for fields in program:
            print(format_bytes(encode(fields)))


if __name__ == "__main__":
    main()
