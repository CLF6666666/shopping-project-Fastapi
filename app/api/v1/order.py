from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dep import get_current_customer
from app.crud.order import (
    add_order,
    delete as crud_delete_order,
    get_order_or_404,
    list_by_owner,
    update_order as crud_update_order,
)
from app.database import get_db
from app.schemas.order import OrderCreate, OrderOut, OrderUpdate

router = APIRouter(prefix="/orders", tags=["订单"])


@router.post("", response_model=OrderOut, status_code=status.HTTP_201_CREATED)
async def create_order(order_create: OrderCreate,
                       db: AsyncSession = Depends(get_db),
                       owner_id: int = Depends(get_current_customer)):
    return await add_order(db, owner_id, order_create)


@router.get("", response_model=list[OrderOut])
async def read_orders(db: AsyncSession = Depends(get_db),
                      owner_id: int = Depends(get_current_customer)):
    return await list_by_owner(db, owner_id)


@router.get("/{order_id}", response_model=OrderOut)
async def read_order(order_id: int,
                     db: AsyncSession = Depends(get_db),
                     owner_id: int = Depends(get_current_customer)):
    return await get_order_or_404(db, owner_id, order_id)


@router.put("/{order_id}", response_model=OrderOut)
async def update_order(order_id: int,
                       order_update: OrderUpdate,
                       db: AsyncSession = Depends(get_db),
                       owner_id: int = Depends(get_current_customer)):
    return await crud_update_order(db, owner_id, order_id, order_update)


@router.delete("/{order_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_order(order_id: int,
                       db: AsyncSession = Depends(get_db),
                       owner_id: int = Depends(get_current_customer)):
    await crud_delete_order(db, owner_id, order_id)
