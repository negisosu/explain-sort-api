from fastapi import APIRouter
from schema import NormalSortInput, NormalSortOutput


def insertion_sort(data: NormalSortInput):
    list=data.initialArray.copy()
    steps=[]
    steps.append(list.copy())
    n = len(list)
    for i in range(1, n):
        for j in range(i, 0,  -1):
            if  list[j] < list[j - 1 ]:
                list[j], list[j - 1] = list[j - 1], list[j]
            else:
                break

        steps.append(list.copy())
    return NormalSortOutput(
		initialArray=data.initialArray,
        sortedArray=list,
        steps=steps
        )
