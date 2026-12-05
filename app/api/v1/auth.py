from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from app.crud.customer import get_by_email, get_by_name, add_customer
from app.database import AsyncSession,get_db
from app.schemas.customer import CustomerCreate,CustomerOut
from app.core.security import check_password,create_token


router = APIRouter(prefix="/auth",tags = ['注册登录'])


@router.post("/register",response_model=CustomerOut,status_code=201)
async def register(customer: CustomerCreate,
                   db:AsyncSession = Depends(get_db)):
    if not await get_by_email(db,customer.email) and not await get_by_name(db,customer.customer_name):
        return await add_customer(db,customer)
    raise HTTPException(status_code=400,
                        detail="用户名或邮箱重复")

@router.post("/login")
async def login(form_data= Depends(OAuth2PasswordRequestForm),
                db:AsyncSession = Depends(get_db)):
    customer = await get_by_name(db,form_data.username)
    if not customer or not check_password(form_data.password,
                                            customer.hashed_password):
        raise HTTPException(status_code=401,
                            detail="用户名或密码错误")
    return create_token(customer.customer_name)