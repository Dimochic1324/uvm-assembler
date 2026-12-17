@echo off
chcp 65001 >nul

echo TEST 1 - копирование массива
python src/assembler.py programs/copy_array.yaml build/copy_array.bin
python src/interpreter.py build/copy_array.bin build/copy_array.json 100-114
type build\copy_array.json
echo.

echo TEST 2 - чтение из пустого стека
python src/assembler.py programs/errors/empty_stack.yaml build/error.bin
python src/interpreter.py build/error.bin build/error.json 0-10
echo.

echo TEST 3 - неверный диапазон
python src/interpreter.py build/copy_array.bin build/error.json 100-5000
echo.

echo TEST 4 - файл не найден
python src/interpreter.py build/no_file.bin build/error.json 0-10
echo.

pause
