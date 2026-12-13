from pydantic import BaseModel,ConfigDict, Field
from typing import Optional


class ProductCreate(BaseModel):
    name:str = Field(min_length=2,max_length=100)
    description: Optional[str] = None
    price: float

class ProductUpdate(BaseModel):
    name:Optional[str]= Field(default=None, min_length=2)
    description:Optional[str]=None
    price: Optional[float] = Field(default=None, gt=0)


class ProductResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]
    price: float
    user_id: int

    model_config = ConfigDict(from_attributes=True)