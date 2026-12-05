from pydantic import BaseModel, Field , EmailStr


class CustomerCreate(BaseModel):
    customer_name: str=Field(...)
    email: EmailStr
    password: str=Field(...)


class CustomerOut(BaseModel):
    id: int
    customer_name: str
    email: EmailStr
    model_config = {'from_attributes': True}


class Token(BaseModel):
    access_token: str
    token_type: str = 'bearer'