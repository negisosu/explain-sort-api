from fastapi import APIRouter
from services.shell import shell_sort
from schema import NormalSortInput, NormalSortOutput

sogaRouter = APIRouter(
    prefix="",
    tags=["Soga"],
)

@sogaRouter.post("/shell", response_model=NormalSortOutput)
async def shell_sort_endpoint(data: NormalSortInput):
    return shell_sort(data)
