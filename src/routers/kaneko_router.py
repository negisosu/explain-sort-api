from fastapi import APIRouter
from services.bubble import bubble_sort
from schema import NormalSortInput, NormalSortOutput

kanekoRouter = APIRouter(
    prefix="",
    tags=["Kaneko"],
)

@kanekoRouter.post("/bubble", response_model=NormalSortOutput)
async def bubble_sort_endpoint(data: NormalSortInput):
    return bubble_sort(data)