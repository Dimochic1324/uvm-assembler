"""Описание команд учебной виртуальной машины."""

COMMAND_SIZE = 2
OPCODE_BITS = 5
OPERAND_BITS = 11
MAX_OPCODE = 2 ** OPCODE_BITS - 1
MAX_OPERAND = 2 ** OPERAND_BITS - 1

CONST = 12
READ = 13
BITREVERSE = 22
WRITE = 30

OPCODES = {
    "const": CONST,
    "read": READ,
    "write": WRITE,
    "bitreverse": BITREVERSE,
}

WITHOUT_OPERAND = [BITREVERSE]


def encode(fields):
    """Перевести поля команды в байты."""
    value = fields["A"] | fields.get("B", 0) << OPCODE_BITS
    return value.to_bytes(COMMAND_SIZE, "little")


def decode(data):
    """Перевести байты команды в поля."""
    value = int.from_bytes(data, "little")
    opcode = value & MAX_OPCODE

    if opcode not in OPCODES.values():
        raise ValueError(f"неизвестный код команды: {opcode}")

    if opcode in WITHOUT_OPERAND:
        return {"A": opcode}

    return {"A": opcode, "B": value >> OPCODE_BITS}
