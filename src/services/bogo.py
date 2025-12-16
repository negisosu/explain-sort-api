from fastapi import APIRouter
from schema import NormalSortInput, NormalSortOutput
import random


def is_sorted(a):
        for i in range(len(a) - 1):
            if a[i] > a[i + 1]:
                return False
        return True

def bogo_sort(data: NormalSortInput):
    arr=data.initialArray.copy()
    steps=[]
    steps.append(arr.copy())

    max_chance = 30
    bogo_count = 0

    while not is_sorted(arr):
        if bogo_count >= max_chance:
            break

        random.shuffle(arr)
        steps.append(arr.copy())
        bogo_count += 1

    if not is_sorted(arr):
        arr = []

    return NormalSortOutput(
		initialArray=data.initialArray,
        sortedArray=arr,
        steps=steps
        )
