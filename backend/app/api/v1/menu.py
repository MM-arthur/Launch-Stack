from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import Optional

from app.api.deps import get_db_session, get_current_user_info
from app.services import MenuService

router = APIRouter(prefix="/system/menu", tags=["菜单管理"])


@router.get(
    "/getRouters",
    summary="获取路由菜单",
    description="根据当前用户角色获取动态路由菜单"
)
async def get_routers(
    db: Session = Depends(get_db_session),
    current_user: dict = Depends(get_current_user_info)
):
    role_ids = current_user.get("roleIds", [])
    return MenuService.get_routers(db=db, role_ids=role_ids)


@router.get(
    "/list",
    summary="获取菜单列表",
    description="查询菜单列表，支持按菜单名、状态筛选"
)
async def list_menus(
    menuName: Optional[str] = None,
    status: Optional[str] = None,
    db: Session = Depends(get_db_session)
):
    return MenuService.get_menu_list(db=db, menu_name=menuName, status=status)


@router.get(
    "/{menu_id}",
    summary="获取菜单详情",
    description="根据菜单ID获取菜单详细信息"
)
async def get_menu(
    menu_id: int,
    db: Session = Depends(get_db_session)
):
    return MenuService.get_menu_by_id(db=db, menu_id=menu_id)
