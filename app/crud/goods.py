from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.goods import Goods
from app.schemas.goods import GoodsCreate, GoodsUpdate


async def add_goods(db: AsyncSession,
                    goods: GoodsCreate):
    result = Goods(**goods.model_dump())
    db.add(result)
    await db.commit()
    await db.refresh(result)
    return result


async def get(db: AsyncSession,
              goods_id: int):
    result = await db.execute(select(Goods).where(Goods.id == goods_id))
    return result.scalar_one_or_none()


async def get_or_404(db: AsyncSession,
                     goods_id: int):
    goods = await get(db, goods_id)
    if goods is None:
        raise HTTPException(status_code=404, detail="商品不存在")
    return goods


async def update_goods(db: AsyncSession,
                       goods_update: GoodsUpdate,
                       goods: Goods):
    update_data = goods_update.model_dump(exclude_unset=True)
    if update_data.get("quantity") is not None:
        from app.crud.order import get_sum_sale
        sum_sale = await get_sum_sale(db, goods.id)
        if update_data["quantity"] < sum_sale:
            raise HTTPException(
                status_code=400,
                detail=f"库存不能低于已卖数量：该商品已卖 {sum_sale} 件",
            )

    for field, value in update_data.items():
        setattr(goods, field, value)
    await db.commit()
    await db.refresh(goods)
    return goods


async def delete_goods(db: AsyncSession,
                       goods_id: int):
    goods = await get_or_404(db, goods_id)
    await db.delete(goods)
    await db.commit()
