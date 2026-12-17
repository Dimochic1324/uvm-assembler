#!/bin/bash
set -e

program=${1:-programs/task.yaml}
range=${2:-100-108}

python3 src/assembler.py "$program" build/program.bin
python3 src/interpreter.py build/program.bin build/dump.json "$range"
cat build/dump.json
