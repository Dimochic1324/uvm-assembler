"""Тесты интерпретатора."""

import json

import pytest

from assembler import assemble, read_source, translate
from commands import decode, encode
from interpreter import (
    Machine,
    bitreverse,
    make_dump,
    parse_range,
    write_dump,
)

ADDRESS = 193
VALUE = 87


def run_program(program):
    machine = Machine(assemble(translate(program)))
    machine.run()
    return machine


@pytest.mark.parametrize("fields", [
    {"A": 12, "B": 87},
    {"A": 13, "B": 215},
    {"A": 30, "B": 2047},
    {"A": 22},
])
def test_decode(fields):
    assert decode(encode(fields)) == fields


def test_const():
    machine = run_program([{"const": 1}, {"const": 2}])

    assert machine.stack == [1, 2]


def test_write_and_read():
    machine = run_program([
        {"const": VALUE},
        {"write": ADDRESS},
        {"read": ADDRESS},
    ])

    assert machine.memory[ADDRESS] == VALUE
    assert machine.stack == [VALUE]


def test_copy_array():
    machine = run_program(read_source("programs/copy_array.yaml"))

    assert machine.memory[100:105] == [5, 12, 87, 400, 2047]
    assert machine.memory[110:115] == [5, 12, 87, 400, 2047]


@pytest.mark.parametrize("value, expected", [
    (0, 0),
    (1, 0b1000000000000000),
    (87, 0b1110101000000000),
    (2047, 0b1111111111100000),
    (65535, 65535),
])
def test_bitreverse(value, expected):
    assert bitreverse(value) == expected
    assert bitreverse(expected) == value


def test_bitreverse_program():
    machine = run_program(read_source("programs/bitreverse.yaml"))

    assert machine.memory[10:14] == [32768, 59904, 65504, 87]
    assert machine.stack == []


@pytest.mark.parametrize("command", [{"write": 10}, "bitreverse"])
def test_empty_stack(command):
    with pytest.raises(ValueError, match="стек пуст"):
        run_program([command])


def test_unknown_opcode():
    with pytest.raises(ValueError, match="неизвестный код"):
        Machine(b"\x00\x00").run()


def test_incomplete_command():
    with pytest.raises(ValueError, match="неполную команду"):
        Machine(b"\xEC")


def test_parse_range():
    assert parse_range("100-108") == (100, 108)
    assert parse_range("0-2047") == (0, 2047)


@pytest.mark.parametrize("text", ["", "5", "a-b", "8-5", "0-2048", "-1-5"])
def test_wrong_range(text):
    with pytest.raises(ValueError):
        parse_range(text)


def test_dump(tmp_path):
    path = tmp_path / "build" / "dump.json"
    write_dump(path, make_dump([0, 7, 8, 9], 1, 2))

    assert json.loads(path.read_text()) == {"1": 7, "2": 8}
