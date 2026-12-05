from fastapi import APIRouter

from app.api.v1 import auth, goods, order, store

router = APIRouter(prefix="/api/v1")
router.include_router(auth.router)
router.include_router(store.router)
router.include_router(goods.router)
router.include_router(order.router)
