from fastapi import APIRouter
from schema import NormalSortInput, NormalSortOutput

bubbleRouter = APIRouter(
    prefix="/bubble",
    tags=["Bubble"],
)


@bubbleRouter.post("", response_model=NormalSortOutput)
async def bubble_sort(data: NormalSortInput):
    list=data.initialArray.copy()
    steps=[]
    steps.append(list.copy())
    for i in range(len(list)):
        for j in range(0, len(list)-i-1):
            if list[j] > list[j+1]:
                    list[j], list[j+1] = list[j+1], list[j]
                    steps.append(list.copy())
    return NormalSortOutput(
		initialArray=data.initialArray,
        sortedArray=list,
        steps=steps
        )