

from fastapi import HTTPException

from app.core.security import hash_password
from app.schemas.customer import CustomerCreate
from app.database import AsyncSession
from app.models.customer import Customer
from sqlalchemy import select


async def add_customer(db:AsyncSession,
                       customer:CustomerCreate):
    hashed_password = hash_password(customer.password)
    result = Customer(customer_name=customer.customer_name,
                      email=customer.email,
                      hashed_password=hashed_password)
    db.add(result)
    await db.commit()
    return result


async def get_by_name(db:AsyncSession,
                      customer_name):
    result = await db.execute(select(Customer).where(Customer.customer_name==customer_name))
    res = result.scalar_one_or_none()
    return res

async def get_by_email(db:AsyncSession,
                       email):
    result = await db.execute(select(Customer).where(Customer.email==email))
    res = result.scalar_one_or_none()
    return res


async def delete_customer(db:AsyncSession,
                          customer_name):
    result = await get_by_name(db,customer_name)
    if result is None:
        raise HTTPException(status_code=404,detail="用户不存在")
    await db.delete(result)
    await db.commit()





