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

def is_earlier(a, b, descending):
    #Возвращает True, если a должно стоять раньше b
    if descending:
        return a > b
    return a < b

def quick(values, descending=False):
    def sort_part(array, left, right, descending):
        if left >= right:
            return
            
        pivot = array[(left + right) // 2]
        i = left
        j = right
        
        while i <= j:
            while is_earlier(array[i], pivot, descending):
                i += 1
            while is_earlier(pivot, array[j], descending):
                j -= 1
                
            if i <= j:
                array[i], array[j] = array[j], array[i]
                i += 1
                j -= 1
                
        sort_part(array, left, j, descending)
        sort_part(array, i, right, descending)

    sort_part(values, 0, len(values) - 1, descending)

def merge(array, descending=False):
    merge_order(array, 0, len(array) - 1, descending)

def merge_order(array, left, right, descending):
    if left >= right:
        return
    
    middle = (left + right) // 2
    
    merge_order(array, left, middle, descending)
    merge_order(array, middle + 1, right, descending)
    
    merge_arrays(array, left, middle, right, descending)

def merge_arrays(array, left, middle, right, descending):
    result = []
    i = left
    j = middle + 1
    
    while i <= middle and j <= right:
        if is_earlier(array[j], array[i], descending):
            result.append(array[j])
            j += 1
        else:
            result.append(array[i])
            i += 1
            
    while i <= middle:
        result.append(array[i])
        i += 1
        
    while j <= right:
        result.append(array[j])
        j += 1
        
    array[left:right+1] = result

def heap_sort(array, i, size, descending):
    while True:
        selected = i
        
        for c in [2 * i + 1, 2 * i + 2]:
            if c < size:
                if is_earlier(array[selected], array[c], descending):
                    selected = c
        
        if selected == i:
            return
        
        array[i], array[selected] = array[selected], array[i]
        
        i = selected

def heap(array, descending=False):
    n = len(array)
    
    for i in range(n // 2 - 1, -1, -1):
       heap_sort(array, i, n, descending)
        
    for end in range(n - 1, 0, -1):
        array[0], array[end] = array[end], array[0]
        
        heap_sort(array, 0, end, descending)

METHODS["bubble"] = bubble
METHODS["selection"] = selection
METHODS["insertion"] = insertion
METHODS["counting"] = counting
METHODS["quick"] = quick
METHODS["merge"] = merge
METHODS["heap"] = heap