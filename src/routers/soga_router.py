from fastapi import APIRouter
from services.shell import shell_sort
from services.stalin import stalin_sort
from schema import NormalSortInput, NormalSortOutput

sogaRouter = APIRouter(
    prefix="",
    tags=["Soga"],
)

@sogaRouter.post("/shell", response_model=NormalSortOutput)
async def shell_sort_endpoint(data: NormalSortInput):
    return shell_sort(data)

@sogaRouter.post("/stalin", response_model=NormalSortOutput)
async def stalin_sort_endpoint(data: NormalSortInput):
    return stalin_sort(data)
