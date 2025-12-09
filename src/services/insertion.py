from fastapi import APIRouter
from schema import NormalSortInput, NormalSortOutput

insertionRouter = APIRouter(
    prefix="/insertion",
    tags=["Insertion"],
)

@insertionRouter.post("", response_model=NormalSortOutput)
async def insertion_sort(data: NormalSortInput):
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
