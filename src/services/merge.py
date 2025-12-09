from fastapi import APIRouter
from schema import NormalSortInput, NormalSortOutput

mergeRouter = APIRouter(
    prefix="/merge",
    tags=["Merge"],
)

@mergeRouter.post("", response_model=NormalSortOutput)
async def merge_sort(data: NormalSortInput):
    list=data.initialArray.copy()
    steps=[]
    steps.append(list.copy())
    def merge(a, low, mid, high, aux):
        aux[low:high + 1] = a[low: high + 1]
        i = low
        j = mid +1

        for k in range(low, high + 1):
            if i > mid:
                a[k] = aux[j]
                j += 1
            elif j > high:
                a[k] = aux[i]
                i += 1
            elif aux[j] < aux[i]:
                a[k] = aux[j]
                j += 1
            else:
                a[k] = aux[i]
                i += 1
        steps.append(a.copy())

    def merge_sort_topdown_sub(a, low, high, aux, prefix):
        if high <= low:
            return

        mid = low + (high - low) //2

        next_prefix: str = prefix + ' '
        merge_sort_topdown_sub(a, low, mid, aux, next_prefix)
        merge_sort_topdown_sub(a, mid +1, high, aux, next_prefix)
        merge(a, low, mid, high, aux)

    def merge_sort_topdown(a):
        aux = a.copy()

        merge_sort_topdown_sub(a, 0, len(a) -1, aux, '')

    merge_sort_topdown(list)

    return NormalSortOutput(
		initialArray=data.initialArray,
        sortedArray=list,
        steps=steps
        )
