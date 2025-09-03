from fastapi import APIRouter
from .gpio import router as gpio_router
from .modbus import router as modbus_router
from .health import router as health_router

router = APIRouter()
router.include_router(gpio_router)
router.include_router(modbus_router)
router.include_router(health_router) 