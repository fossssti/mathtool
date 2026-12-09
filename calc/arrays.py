import random
import sys

MIN_VALUE = -100
MAX_VALUE = 100
MAX_COUNT = 1_000_000
MAX_SEARCH = 1000

def generate(count, low=MIN_VALUE, high=MAX_VALUE, seed=None):
    #Генерация списка случайных чисел
    random.seed(seed)
    result = []
    for i in range(count):
        result.append(random.randint(low, high))
    return result

def check_count(count):
    #Проверка кол-ва элементов на допустимый диапазон 
    if not 1 <= count <= MAX_COUNT:
        raise ValueError(f"ОШИБКА: количество элементов вне диапазона 1..{MAX_COUNT}")

def check_bounds(low, high):
    # Проверка корректности границ генерации
    if not (MIN_VALUE <= low <= high <= MAX_VALUE):
        raise ValueError(f"ОШИБКА: границы должны быть в диапазоне {MIN_VALUE}..{MAX_VALUE}, min <= max")

def check_search_value(value):
    # Проверка, что модуль искомого значения не превышает MAX_SEARCH
    if abs(value) > MAX_SEARCH:
        raise ValueError(f"ОШИБКА: модуль искомого значения не больше {MAX_SEARCH}")

def check_range(values):
    # Проверка, что все элементы массива лежат в диапазоне
    for v in values:
        if not MIN_VALUE <= v <= MAX_VALUE:
            raise ValueError(f"ОШИБКА: значение {v} вне диапазона {MIN_VALUE}..{MAX_VALUE}")

def is_sorted_ascending(values):
    # Проверка отсортировки массива по возрастанию
    for i in range(len(values)-1):
        if values[i] > values[i + 1]:
            return False
    return True

def binary_search(values, target):
    # Двоичный поиск
    left = 0
    right = len(values) - 1
    while left <= right:
        middle = (left+right)//2
        if values[middle] == target:
            return middle
        if values[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return None

def read_array(path):
    # Чтение массива из файла/клавиатуры
    if path:
        with open(path, encoding="utf-8-sig") as f:
            text = f.read()
    else:
        lines = []
        while True:
            try:
                line = input("Введите числа:")
            except EOFError:
                print(file=sys.stderr)
                break
            if not line.strip():
                break
            lines.append(line)
        text = " ".join(lines)
    text = text.replace(",", "")
    words = text.split()
    try:
        values = [int(w) for w in words]
    except ValueError:
        raise ValueError("ОШИБКА: массив содержит не целые числа")

    if not values:
        raise ValueError("ОШИБКА: массив пуст")
    if len(values) > MAX_COUNT:
        raise ValueError(f"ОШИБКА: элементов больше {MAX_COUNT}")
    check_range(values)
    return values

def write_array(values, path):
    #Запись массива одной строкой
    line = " ".join(str(x) for x in values) + "\n"
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    return len(values)

def shuffle(values, seed=None):
    rng = random.Random(seed)
    for i in range(len(values) - 1, 0, -1):
        j = rng.randint(0, i)
        values[i], values[j] = values[j], values[i]
        