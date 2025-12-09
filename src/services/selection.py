from fastapi import APIRouter
from schema import NormalSortInput, NormalSortOutput

selectionRouter = APIRouter(
    prefix="/selection",
    tags=["Selection"],
)

@selectionRouter.post("", response_model=NormalSortOutput)
async def selection_sort(data: NormalSortInput):
    list=data.initialArray.copy()
    steps=[]
    steps.append(list.copy())
    n = len(list)
    for i in range(0, n):
        min = i
        for j in range(i + 1, n):
            if list[j] < list[min]:
                min = j

        list[i], list[min] =  list[min], list[i]
        steps.append(list.copy())
    return NormalSortOutput(
		initialArray=data.initialArray,
        sortedArray=list,
        steps=steps
        )
