from pydantic import BaseModel, Field


class StoreCreate(BaseModel):
    name: str
    address: str
    phone: str= Field(...,min_length=11,max_length=11)

class StoreUpdate(BaseModel):
    name: str | None = None
    address: str | None = None
    phone: str | None = Field(None, min_length=11, max_length=11)


class StoreOut(BaseModel):
    id: int
    name: str
    address: str
    phone: str
    model_config = {'from_attributes': True}

