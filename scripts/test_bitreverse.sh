#!/bin/bash

echo 'TEST 1 - команда bitreverse'
python3 src/assembler.py programs/bitreverse.yaml build/bitreverse.bin
python3 src/interpreter.py build/bitreverse.bin build/bitreverse.json 10-13
cat build/bitreverse.json
echo
