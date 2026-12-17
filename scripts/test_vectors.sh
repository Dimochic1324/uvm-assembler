#!/bin/bash

echo 'TEST 1 - тестовая задача'
python3 src/assembler.py programs/task.yaml build/task.bin
python3 src/interpreter.py build/task.bin build/task.json 100-108
cat build/task.json
echo

echo 'TEST 2 - степени двойки'
python3 src/assembler.py programs/example_1.yaml build/example_1.bin
python3 src/interpreter.py build/example_1.bin build/example_1.json 0-8
cat build/example_1.json
echo

echo 'TEST 3 - граничные значения'
python3 src/assembler.py programs/example_2.yaml build/example_2.bin
python3 src/interpreter.py build/example_2.bin build/example_2.json 500-508
cat build/example_2.json
echo

echo 'TEST 4 - произвольные числа'
python3 src/assembler.py programs/example_3.yaml build/example_3.bin
python3 src/interpreter.py build/example_3.bin build/example_3.json 2039-2047
cat build/example_3.json
echo
