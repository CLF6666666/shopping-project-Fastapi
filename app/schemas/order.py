from pydantic import BaseModel, Field


class OrderCreate(BaseModel):
    goods_id: int
    sale: int = Field(..., gt=0)


class OrderUpdate(BaseModel):
    sale: int|None = Field(None,gt=0)
    completed: bool|None = None


class OrderOut(BaseModel):
    id: int
    owner_id: int
    goods_id: int
    sale: int
    completed: bool
    model_config = {'from_attributes': True}