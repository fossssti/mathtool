from calc.arrays import MIN_VALUE, MAX_VALUE

METHODS = {}

def out_of_order(a, b, descending):
    if descending:
        return a<b
    return a>b

def bubble(values, descending=False):
    n=len(values)
    for i in range(n-1):
        swapped = False
        for j in range(n-1-i):
            if out_of_order(values[j], values[j+1], descending):
                values[j], values[j+1] = values[j+1], values[j]
                swapped = True
        if not swapped:
            break

def selection(values, descending=False):
    # Сортировка выбором
    n = len(values)
    for i in range(n-1):
        best=i
        for j in range(i+1, n):
            if out_of_order(values[best], values[j], descending):
                best = j
        values[i], values[best] = values[best], values[i]

def insertion(values, descending=False):
    # Сортировка вставками
    n = len(values)
    for i in range(1, n):
        current = values[i]
        j = i
        while j>0 and out_of_order(values[j-1], current, descending):
            values[j] = values[j-1]
            j -= 1
        values[j] = current

def counting(values, descending=False):
    # Сортировка подсчётом
    size = MAX_VALUE - MIN_VALUE + 1
    counters = [0]*size
    for v in values:
        counters[v - MIN_VALUE] += 1
    if descending:
        order = range(size - 1, -1. -1)
    else:
        order = range(size)

    k = 0
    for number in order:
        for i in range(counters[number]):
            values[k] = number + MIN_VALUE
            k += 1

METHODS["bubble"] = bubble
METHODS["selection"] = selection
METHODS["insertion"] = insertion
METHODS["counting"] = counting