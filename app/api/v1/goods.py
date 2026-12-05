from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud.goods import (
    add_goods,
    delete_goods as crud_delete_goods,
    get_or_404,
    update_goods as crud_update_goods,
)
from app.database import get_db
from app.schemas.goods import GoodsCreate, GoodsOut, GoodsUpdate

router = APIRouter(prefix="/goods", tags=["商品"])


@router.post("", response_model=GoodsOut, status_code=status.HTTP_201_CREATED)
async def create_goods(goods_create: GoodsCreate,
                       db: AsyncSession = Depends(get_db)):
    return await add_goods(db, goods_create)


@router.get("/{goods_id}", response_model=GoodsOut)
async def read_goods(goods_id: int,
                     db: AsyncSession = Depends(get_db)):
    return await get_or_404(db, goods_id)


@router.put("/{goods_id}", response_model=GoodsOut)
async def update_goods(goods_id: int,
                       goods_update: GoodsUpdate,
                       db: AsyncSession = Depends(get_db)):
    goods = await get_or_404(db, goods_id)
    return await crud_update_goods(db, goods_update, goods)


@router.delete("/{goods_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_goods(goods_id: int,
                       db: AsyncSession = Depends(get_db)):
    await crud_delete_goods(db, goods_id)
