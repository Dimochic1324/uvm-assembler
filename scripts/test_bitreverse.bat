@echo off
chcp 65001 >nul

echo TEST 1 - команда bitreverse
python src/assembler.py programs/bitreverse.yaml build/bitreverse.bin
python src/interpreter.py build/bitreverse.bin build/bitreverse.json 10-13
type build\bitreverse.json
echo.

pause
