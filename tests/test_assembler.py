"""Тесты ассемблера."""

import pytest

from assembler import (
    assemble,
    format_bytes,
    read_source,
    translate,
    write_binary,
)


def test_spec_fields():
    program = translate(read_source("programs/spec_test.yaml"))

    assert program == [
        {"A": 12, "B": 87},
        {"A": 13, "B": 215},
        {"A": 30, "B": 193},
        {"A": 22},
    ]


def test_spec_bytes():
    program = translate(read_source("programs/spec_test.yaml"))

    assert assemble(program) == bytes([
        0xEC, 0x0A,
        0xED, 0x1A,
        0x3E, 0x18,
        0x16, 0x00,
    ])


def test_format_bytes():
    assert format_bytes(bytes([0xEC, 0x0A])) == "0xEC, 0x0A"


def test_write_binary(tmp_path):
    path = tmp_path / "build" / "program.bin"
    write_binary(path, b"\xEC\x0A")

    assert path.read_bytes() == b"\xEC\x0A"


def test_operand_limits():
    program = translate([{"const": 0}, {"const": 2047}])

    assert [fields["B"] for fields in program] == [0, 2047]


@pytest.mark.parametrize("command", [
    "jump",
    "read",
    5,
    {"const": -1},
    {"const": 2048},
    {"const": "abc"},
    {"const": True},
    {"const": None},
    {"bitreverse": 1},
    {"const": 1, "write": 2},
])
def test_wrong_command(command):
    with pytest.raises(ValueError):
        translate([command])


def test_error_contains_command_number():
    with pytest.raises(ValueError, match="команда 2"):
        translate([{"const": 1}, "jump"])


def test_wrong_yaml():
    with pytest.raises(ValueError):
        read_source("programs/errors/bad_yaml.yaml")


def test_program_is_not_list(tmp_path):
    path = tmp_path / "program.yaml"
    path.write_text("const: 5", encoding="utf-8")

    with pytest.raises(ValueError):
        read_source(path)
