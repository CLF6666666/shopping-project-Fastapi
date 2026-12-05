from fastapi import HTTPException
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud.goods import get as get_goods
from app.models.order import Order
from app.schemas.order import OrderCreate, OrderUpdate


async def get_sum_sale(db: AsyncSession, goods_id: int) -> int:
    result = await db.execute(
        select(func.sum(Order.sale)).where(Order.goods_id == goods_id)
    )
    return result.scalar_one_or_none() or 0


async def check_stock(db: AsyncSession,
                      goods_id: int,
                      new_sale: int,
                      old_sale: int = 0):
    goods = await get_goods(db, goods_id)
    if goods is None:
        raise HTTPException(status_code=404, detail="商品不存在")

    sum_sale = await get_sum_sale(db, goods_id)
    total_sale = sum_sale - old_sale + new_sale
    if total_sale > goods.quantity:
        raise HTTPException(
            status_code=400,
            detail=f"库存不足：该商品累计销量 {total_sale} 件，超过库存 {goods.quantity} 件",
        )


async def add_order(db: AsyncSession,
                    owner_id: int,
                    order_create: OrderCreate):
    await check_stock(db, order_create.goods_id, order_create.sale)
    result = Order(owner_id=owner_id,
                   goods_id=order_create.goods_id,
                   sale=order_create.sale)
    db.add(result)
    await db.commit()
    await db.refresh(result)
    return result


async def get_order(db: AsyncSession,
                    owner_id: int,
                    order_id: int):
    result = await db.execute(select(Order).where(Order.id == order_id,
                                                  Order.owner_id == owner_id))
    return result.scalar_one_or_none()


async def get_order_or_404(db: AsyncSession,
                           owner_id: int,
                           order_id: int):
    order = await get_order(db, owner_id, order_id)
    if order is None:
        raise HTTPException(status_code=404, detail="订单不存在")
    return order


async def update_order(db: AsyncSession,
                       owner_id: int,
                       order_id: int,
                       order_update: OrderUpdate):
    order = await get_order_or_404(db, owner_id, order_id)
    update_data = order_update.model_dump(exclude_unset=True)

    if "sale" in update_data:
        await check_stock(db, order.goods_id, update_data["sale"], order.sale)

    for field, value in update_data.items():
        setattr(order, field, value)
    await db.commit()
    await db.refresh(order)
    return order


async def list_by_owner(db: AsyncSession,
                        owner_id: int):
    result = await db.execute(select(Order).where(Order.owner_id == owner_id))
    return result.scalars().all()


async def delete(db: AsyncSession,
                 owner_id: int,
                 order_id: int):
    order = await get_order_or_404(db, owner_id, order_id)
    await db.delete(order)
    await db.commit()
