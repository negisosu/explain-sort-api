from schema import NormalSortInput, NormalSortOutput

def stalin_sort(data: NormalSortInput):
    arr = data.initialArray.copy()
    steps = []

    # 初期状態
    steps.append(arr.copy())

    if not arr:
        return NormalSortOutput(
            initialArray=data.initialArray,
            sortedArray=[],
            steps=steps
        )

    result = [arr[0]]
    last = arr[0]

    for x in arr[1:]:
        if x >= last:
            result.append(x)
            last = x
        # else: 粛清（削除）

        # 各ステップを記録
        steps.append(result.copy())

    return NormalSortOutput(
        initialArray=data.initialArray,
        sortedArray=result,
        steps=steps
    )
