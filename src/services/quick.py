from fastapi import APIRouter
from schema import NormalSortInput, NormalSortOutput

def partition(list, low, high, steps):
    v = list[low]
    i = low + 1
    j = high

    while True:
        while (i < high) and (list[i] < v):
            i += 1

        while (low + 1 < j) and  (v <= list[j]):
            j -= 1

        if j <= i:
            break

        list[i], list[j] = list[j], list[i]

    if (j < i) or (list[i] < v):
        list[low], list[j] = list[j], list[low]
        pivot = j
    else:
        pivot = low

    steps.append(list.copy())
    return pivot

def quick_sort_sub(list, low, high, steps):
    if high <= low:
        return

    pivot = partition(list, low, high, steps)
    quick_sort_sub(list, low, pivot - 1, steps)
    quick_sort_sub(list, pivot + 1, high, steps)

def quick_sort(data: NormalSortInput):
    list=data.initialArray.copy()
    steps=[]
    steps.append(list.copy())
    quick_sort_sub(list, 0, len(list) - 1, steps)
    return NormalSortOutput(
		initialArray=data.initialArray,
        sortedArray=list,
        steps=steps
        )
