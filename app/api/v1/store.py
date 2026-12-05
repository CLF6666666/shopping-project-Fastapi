from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud.store import (
    add_store,
    delete_store as crud_delete_store,
    get_store_or_404,
    list_by_goods,
    update_store as crud_update_store,
)
from app.database import get_db
from app.schemas.goods import GoodsOut
from app.schemas.store import StoreCreate, StoreOut, StoreUpdate

router = APIRouter(prefix="/stores", tags=["店铺"])


@router.post("", response_model=StoreOut, status_code=status.HTTP_201_CREATED)
async def create_store(store_create: StoreCreate,
                       db: AsyncSession = Depends(get_db)):
    return await add_store(store_create, db)


@router.get("/{store_id}", response_model=StoreOut)
async def read_store(store_id: int,
                     db: AsyncSession = Depends(get_db)):
    return await get_store_or_404(db, store_id)


@router.get("/{store_id}/goods", response_model=list[GoodsOut])
async def read_store_goods(store_id: int,
                           db: AsyncSession = Depends(get_db)):
    await get_store_or_404(db, store_id)
    return await list_by_goods(db, store_id)


@router.put("/{store_id}", response_model=StoreOut)
async def update_store(store_id: int,
                       store_update: StoreUpdate,
                       db: AsyncSession = Depends(get_db)):
    store = await get_store_or_404(db, store_id)
    return await crud_update_store(db, store_update, store)


@router.delete("/{store_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_store(store_id: int,
                       db: AsyncSession = Depends(get_db)):
    await crud_delete_store(db, store_id)
