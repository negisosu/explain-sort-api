from fastapi import APIRouter
from services.bubble import bubble_sort
from services.merge import merge_sort
from services.quick import quick_sort
from services.bozo import bozo_sort
from schema import NormalSortInput, NormalSortOutput

kanekoRouter = APIRouter(
    prefix="",
    tags=["Kaneko"],
)

@kanekoRouter.post("/bubble", response_model=NormalSortOutput)
async def bubble_sort_endpoint(data: NormalSortInput):
    return bubble_sort(data)

@kanekoRouter.post("/merge", response_model=NormalSortOutput)
async def merge_sort_endpoint(data: NormalSortInput):
    return merge_sort(data)

@kanekoRouter.post("/quick", response_model=NormalSortOutput)
async def quick_sort_endpoint(data: NormalSortInput):
    return quick_sort(data)

@kanekoRouter.post("/bozo", response_model=NormalSortOutput)
async def bozo_sort_endpoint(data: NormalSortInput):
    return bozo_sort(data)
