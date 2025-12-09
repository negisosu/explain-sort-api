from fastapi import APIRouter
from schema import NormalSortInput, NormalSortOutput

shellRouter = APIRouter(
    prefix="/shell",
    tags=["Shell"],
)

@shellRouter.post("", response_model=NormalSortOutput)
async def shell_sort(data: NormalSortInput):
    arr = data.initialArray.copy()
    steps = []
    steps.append(arr.copy())

    n = len(arr)
    gap = n // 2

    while gap > 0:
        for i in range(gap, n):
            temp = arr[i]
            j = i
            while j >= gap and arr[j - gap] > temp:
                arr[j] = arr[j - gap]
                j -= gap
                steps.append(arr.copy())

            arr[j] = temp
            steps.append(arr.copy())
        gap //= 2

    return NormalSortOutput(
        initialArray=data.initialArray,
        sortedArray=arr,
        steps=steps
    )
