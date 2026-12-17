"""Описание команд учебной виртуальной машины."""

COMMAND_SIZE = 2
OPCODE_BITS = 5
OPERAND_BITS = 11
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
