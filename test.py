from calc.sorting import counting, merge, bubble, selection, insertion, quick, heap
from calc.arrays import generate
import time


ls = generate(count=7000)


def sort(f):
    lg = ls.copy()
    t = time.perf_counter()
    f(lg)
    t = time.perf_counter() - t
    print(f, t)

sort(counting)
sort(merge)
sort(bubble)
sort(selection)
sort(insertion)
sort(quick)
sort(heap)
