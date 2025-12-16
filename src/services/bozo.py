from fastapi import APIRouter
from schema import NormalSortInput, NormalSortOutput
import random


def is_sorted(a):
        for i in range(len(a) - 1):
            if a[i] > a[i + 1]:
                return False
        return True

def bozo_sort(data: NormalSortInput):
    list=data.initialArray.copy()
    steps=[]
    steps.append(list.copy())
    n = len(list)

    max_chance = 30
    bozo_count = 0

    while not is_sorted(list):
        if bozo_count >= max_chance:
            break

        i = random.randrange(n)
        j = random.randrange(n)
        list[i], list[j] = list[j], list[i]
        bozo_count += 1

        steps.append(list.copy())

    if not is_sorted(list):
        list = []
    return NormalSortOutput(
		initialArray=data.initialArray,
        sortedArray=list,
        steps=steps
        )
