"""Описание команд учебной виртуальной машины."""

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
