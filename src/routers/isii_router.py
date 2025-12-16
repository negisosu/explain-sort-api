from fastapi import APIRouter
from services.selection import selection_sort
from services.insertion import insertion_sort
from schema import NormalSortInput, NormalSortOutput

isiiRouter = APIRouter(
    prefix="",
    tags=["Isii"],
)

@isiiRouter.post("/selection", response_model=NormalSortOutput)
async def selection_sort_endpoint(data: NormalSortInput):
    return selection_sort(data)

@isiiRouter.post("/insertion", response_model=NormalSortOutput)
async def insertion_sort_endpoint(data: NormalSortInput):
    return insertion_sort(data)
