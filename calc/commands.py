from calc import selection  
from calc import arrays
import sys
import time

from calc import arrays
from calc import sorting

def measure(name, operation, parameters):
    # Измерение времени расчётной операции, результата в stderr
    start = time.perf_counter()
    result = operation(*parameters)
    elapsed = time.perf_counter() - start
    print(f"Время операции {name}: {elapsed:.6f} c", file=sys.stderr)
    return result

def handle_fill(args):
    arrays.check_count(args.count)
    low = args.min if args.min is not None else arrays.MIN_VALUE
    high = args.max if args.max is not None else arrays.MAX_VALUE
    arrays.check_bounds(low, high)
    values = measure("fill", arrays.generate, [args.count, low, high, args.seed])
    if args.output:
        written = arrays.write_array(values, args.output)
        print(f"Записано элементов: {written} в файл {args.output}")
    else:
        print(" ".join(str(x) for x in values))
    return 0

def handle_sort(args):
    values = arrays.read_array(args.input)
    method = sorting.METHODS[args.method]
    descending = args.order == "desc"
    measure(f"sort ({args.method})", method, [values, descending])
    if args.output:
        written = arrays.write_array(values, args.output)
        print(f"Записано элементов: {written} в файл {args.output}")
    print("Массив отсортирован")
    return 0

def handle_search(args):
    arrays.check_search_value(args.value)
    values = arrays.read_array(args.input)
    if not arrays.is_sorted_ascending(values):
        raise ValueError("ОШИБКА: массив не упорядочен по возрастанию")
    index = measure("search", arrays.binary_search, [values, args.value])
    if index is None:
        print("Значение {args.value} не найдено")
        return 1
    print(f"Значение {args.value} имеет элемент с индексом {index + 1}")
    return 0

def handle_select(args):
    start = time.perf_counter()
    values = arrays.read_array(args.input)
    result = selection.statistic(values, args.rank, args.seed)
    elapsed = time.perf_counter() - start
    print(f"Значение порядковой статистики: {result}", f"Время операции: {elapsed:.6f} c",)
    return 0

def handle_shuffle(args):
    values = arrays.read_array(args.input)
    arrays.shuffle(values, args.seed)
    
    if args.output:
        written = arrays.write_array(values, args.output)
        print(f"Записано элементов: {written} в файл {args.output}")
    else:
        print(" ".join(str(x) for x in values))
    print("Массив перемешан.")
    return 0