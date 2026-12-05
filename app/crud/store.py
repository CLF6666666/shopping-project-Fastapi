from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.goods import Goods
from app.models.store import Store
from app.schemas.store import StoreCreate, StoreUpdate


async def add_store(store_create: StoreCreate,
                    db: AsyncSession):
    result = Store(**store_create.model_dump())
    db.add(result)
    await db.commit()
    await db.refresh(result)
    return result


async def get_store(db: AsyncSession,
                    store_id: int):
    result = await db.execute(select(Store).where(Store.id == store_id))
    return result.scalar_one_or_none()


async def get_store_or_404(db: AsyncSession,
                           store_id: int):
    store = await get_store(db, store_id)
    if store is None:
        raise HTTPException(status_code=404, detail="店铺不存在")
    return store


async def update_store(db: AsyncSession,
                       store_update: StoreUpdate,
                       store: Store):
    for field, value in store_update.model_dump(exclude_unset=True).items():
        setattr(store, field, value)
    await db.commit()
    await db.refresh(store)
    return store


async def list_by_goods(db: AsyncSession,
                        store_id: int):
    result = await db.execute(select(Goods).where(Goods.store_id == store_id))
    return result.scalars().all()


async def delete_store(db: AsyncSession,
                       store_id: int):
    store = await get_store_or_404(db, store_id)
    await db.delete(store)
    await db.commit()
