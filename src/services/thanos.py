
from schema import NormalSortInput, NormalSortOutput
import random



def thanos_sort(data: NormalSortInput):
    arr=data.initialArray.copy()
    steps=[]
    steps.append(arr.copy())

    n = len(arr)
    survivor_count = n // 2

    survivor_indices = sorted(random.sample(range(n), survivor_count))
    arr = [arr[i] for i in survivor_indices]

    steps.append(arr.copy())
    return NormalSortOutput(
		initialArray=data.initialArray,
        sortedArray=arr,
        steps=steps
        )
