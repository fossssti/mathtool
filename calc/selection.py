import random


def partition(array, left, right, rng):
    #q = случайный индекс 
    q = rng.randint(left, right)
    
    array[q], array[right] = array[right], array[q]
    
    pivot = array[right]
    i = left
    
    for j in range(left, right):
        if array[j] <= pivot:
            array[i], array[j] = array[j], array[i]
            i += 1
            
    array[i], array[right] = array[right], array[i]
    
    return i

def statistic(values, k, seed=None):
    if not values:
        raise ValueError("Массив пуст")
    if isinstance(k, bool) or not isinstance(k, int):
        raise ValueError("k должно быть целым числом")
    if not (1 <= k <= len(values)):
        raise ValueError(f"k должно быть от 1 до {len(values)}")
        
    rng = random.Random(seed)
    target = k - 1
    left = 0
    right = len(values) - 1
    
    while left < right:
        p = partition(values, left, right, rng)
        if target == p:
            return values[p]
        if target < p:
            right = p - 1
        else:
            left = p + 1
            
    return values[left]