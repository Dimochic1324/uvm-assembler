@echo off
chcp 65001 >nul

echo TEST 1 - тестовая задача
python src/assembler.py programs/task.yaml build/task.bin
python src/interpreter.py build/task.bin build/task.json 100-108
type build\task.json
echo.

echo TEST 2 - степени двойки
python src/assembler.py programs/example_1.yaml build/example_1.bin
python src/interpreter.py build/example_1.bin build/example_1.json 0-8
type build\example_1.json
echo.

echo TEST 3 - граничные значения
python src/assembler.py programs/example_2.yaml build/example_2.bin
python src/interpreter.py build/example_2.bin build/example_2.json 500-508
type build\example_2.json
echo.

echo TEST 4 - произвольные числа
python src/assembler.py programs/example_3.yaml build/example_3.bin
python src/interpreter.py build/example_3.bin build/example_3.json 2039-2047
type build\example_3.json
echo.

pause
