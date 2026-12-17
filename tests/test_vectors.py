"""Тесты программ для тестовой задачи."""

import pytest

from assembler import assemble, read_source, translate
from interpreter import MEMORY_SIZE, Machine

VECTOR_SIZE = 9


@pytest.mark.parametrize("name, start, expected", [
    ("task", 100, [
        32768, 16384, 49152, 8192, 40960, 24576, 57344, 4096, 36864,
    ]),
    ("example_1", 0, [
        32768, 16384, 8192, 4096, 2048, 1024, 512, 256, 128,
    ]),
    ("example_2", 500, [
        0, 65504, 32, 65472, 43520, 21760, 65280, 61440, 32768,
    ]),
    ("example_3", 2039, [
        59904, 60160, 33536, 26624, 6080, 62432, 37056, 22496, 34816,
    ]),
])
def test_vector(name, start, expected):
    program = read_source(f"programs/{name}.yaml")
    machine = Machine(assemble(translate(program)))
    machine.run()

    end = start + VECTOR_SIZE
    other_cells = machine.memory[:start] + machine.memory[end:]

    assert machine.memory[start:end] == expected
    assert other_cells == [0] * (MEMORY_SIZE - VECTOR_SIZE)
    assert machine.stack == []
