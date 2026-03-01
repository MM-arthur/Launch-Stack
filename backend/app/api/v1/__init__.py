from fastapi import APIRouter

from app.api.v1 import auth, user, role, menu, product, ai

api_router = APIRouter()

api_router.include_router(auth.router)
api_router.include_router(user.router)
api_router.include_router(role.router)
api_router.include_router(menu.router)
api_router.include_router(product.router)
api_router.include_router(ai.router)
