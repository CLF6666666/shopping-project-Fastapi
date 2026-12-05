from pydantic import BaseModel, Field


class GoodsCreate(BaseModel):
    name: str = Field(...)
    price: float = Field(...,gt=0)
    quantity: int = Field(...,gt=0)
    store_id: int


class GoodsUpdate(BaseModel):
    price: float|None = Field(None,gt=0)
    quantity: int|None = Field(None,gt=0)
    store_id: int|None = Field(None,gt=0)


class GoodsOut(BaseModel):
    id: int
    name: str
    price: float
    quantity: int
    store_id: int
    model_config = {'from_attributes': True}
