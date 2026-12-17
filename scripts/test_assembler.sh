#!/bin/bash

echo 'TEST 1 - команды из спецификации'
python3 src/assembler.py programs/spec_test.yaml build/spec_test.bin --test
echo

echo 'TEST 2 - неизвестная команда'
python3 src/assembler.py programs/errors/unknown_command.yaml build/error.bin
echo

echo 'TEST 3 - слишком большой операнд'
python3 src/assembler.py programs/errors/big_operand.yaml build/error.bin
echo

echo 'TEST 4 - операнд не указан'
python3 src/assembler.py programs/errors/no_operand.yaml build/error.bin
echo

echo 'TEST 5 - ошибка в YAML'
python3 src/assembler.py programs/errors/bad_yaml.yaml build/error.bin
echo

echo 'TEST 6 - файл не найден'
python3 src/assembler.py programs/no_file.yaml build/error.bin
echo
