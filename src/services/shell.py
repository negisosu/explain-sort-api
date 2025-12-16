from fastapi import APIRouter
from schema import NormalSortInput, NormalSortOutput

def shell_sort(data: NormalSortInput):
    list = data.initialArray.copy()
    steps = []

    steps.append(list.copy())

    n = len(list)
    gap = n // 2

    while gap > 0:
        for i in range(gap, n):
            temp = list[i]
            j = i

            while j >= gap and list[j - gap] > temp:
                list[j] = list[j - gap]
                j -= gap

            if j != i:
                list[j] = temp
                steps.append(list.copy())

        gap //= 2

    return NormalSortOutput(
        initialArray=data.initialArray,
        sortedArray=list,
        steps=steps
    )
