from fastapi import APIRouter
from app.api.endpoints.productos_endponits import productosrouter


router = APIRouter()

router.include_router(productosrouter)