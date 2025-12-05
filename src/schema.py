from pydantic import BaseModel
from typing import List

class NormalSortInput(BaseModel):
    initialArray: List[int]

class NormalSortOutput(BaseModel):
    initialArray: List[int]
    sortedArray: List[int]
    steps: List[List[int]]
