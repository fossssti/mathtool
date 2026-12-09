import argparse

def set_parser():
    parser = argparse.ArgumentParser(prog="mathtool", description = "mathtool - решение уравнений", allow_abbrev= False)
    commands = parser.add_subparsers(dest="command")

    #solve
    parser_solve = commands.add_parser("solve", help="Решение уравнений ax^2+bx+c=0 ", allow_abbrev= False)   
    parser_solve.add_argument("-a", type=int)
    parser_solve.add_argument("-b", type=int)
    parser_solve.add_argument("-c", type=int)

    #stats
    parser_stats=commands.add_parser("stats", help="Показатели последовательности", allow_abbrev= False)
    parser_stats.add_argument("--input",help="Имя файла с числами")

    #series
    parser_series=commands.add_parser("series", help="сумма ряда", allow_abbrev=False)
    parser_series.add_argument("--func", required=True, help="Имя ряда")
    group = parser_series.add_mutually_exclusive_group(required=True)
    group.add_argument("--terms", type=int, help="Количество слагаемых")
    group.add_argument("--eps", type=float, help="Точность")

    #integrate
    parser_integrate = commands.add_parser("integrate", help="Интегрирование", allow_abbrev=False)
    parser_integrate.add_argument("--func", required=True, help="Имя функции")
    parser_integrate.add_argument("--from", dest="start", type=float, required=True, help="Нижний предел")
    parser_integrate.add_argument("--to", dest="end", type=float, required=True, help="Верхний предел")
    parser_integrate.add_argument("--steps", type=int, required=True, help="Число шагов")

    #fill
    parser_fill = commands.add_parser("fill", help="Сгенерировать массив", allow_abbrev=False)
    parser_fill.add_argument("-c", "--count", type=int, required=True, help="Количество элементов")
    parser_fill.add_argument("--min", type=int, default=None, help="Минимальное значение")
    parser_fill.add_argument("--max", type=int, default=None, help="Максимальное значение")
    parser_fill.add_argument("--seed", type=int, default=None, help="Начальное значение генератора")
    parser_fill.add_argument("-o", "--output", help="Файл для результата")

    #sort
    parser_sort = commands.add_parser("sort", help="Сортировка массива", allow_abbrev=False)    
    parser_sort.add_argument("-m", "--method", required=True, choices=["bubble", "selection", "insertion", "counting","quick", "merge", "heap" ])
    parser_sort.add_argument("--order", choices=["asc", "desc"], default="asc")
    parser_sort.add_argument("-i", "--input", help="Файл с исходным массиовм")
    parser_sort.add_argument("-o", "--output", help="Файл для результата")

    #search
    parser_search = commands.add_parser("search", help="Двоичный поиск", allow_abbrev=False)
    parser_search.add_argument("-v", "--value", type=int, required=True, help="Искомое число")
    parser_search.add_argument("-i", "--input", help="Файл с массивом по возрастанию")

    #select
    parser_select = commands.add_parser("select", help="Поиск k-й порядковой статистики", allow_abbrev=False)
    parser_select.add_argument("-k", "--rank", type=int, required=True, help="Номер статистики (от 1)")
    parser_select.add_argument("-i", "--input", help="Файл с исходным массивом")
    parser_select.add_argument("--seed", type=int, default=None, help="Начальное значение генератора")

    #shuffle
    parser_shuffle = commands.add_parser("shuffle", help="Перемешивание массива", allow_abbrev=False)
    parser_shuffle.add_argument("-i", "--input", help="Файл с исходным массивом")
    parser_shuffle.add_argument("--seed", type=int, default=None, help="Начальное значение генератора")
    parser_shuffle.add_argument("-o", "--output", help="Файл для результата")
        
    return parser