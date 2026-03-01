from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import Optional

from app.api.deps import get_db_session
from app.schemas.role import RoleCreate, RoleUpdate, AssignMenusRequest
from app.services import RoleService

router = APIRouter(prefix="/system/role", tags=["角色管理"])


@router.get(
    "/list",
    summary="获取角色列表",
    description="分页查询角色列表，支持按角色名、权限字符、状态筛选"
)
async def list_roles(
    pageNum: int = 1,
    pageSize: int = 10,
    roleName: Optional[str] = None,
    roleKey: Optional[str] = None,
    status: Optional[str] = None,
    db: Session = Depends(get_db_session)
):
    return RoleService.get_role_list(
        db=db,
        page_num=pageNum,
        page_size=pageSize,
        role_name=roleName,
        role_key=roleKey,
        status=status
    )


@router.get(
    "/optionselect",
    summary="获取角色选项",
    description="获取所有角色选项，用于下拉选择"
)
async def option_select(
    db: Session = Depends(get_db_session)
):
    return RoleService.get_option_select(db=db)


@router.get(
    "/{role_id}",
    summary="获取角色详情",
    description="根据角色ID获取角色详细信息"
)
async def get_role(
    role_id: int,
    db: Session = Depends(get_db_session)
):
    return RoleService.get_role_by_id(db=db, role_id=role_id)


@router.post(
    "",
    summary="创建角色",
    description="创建新角色，可同时分配菜单权限"
)
async def create_role(
    role_data: RoleCreate,
    db: Session = Depends(get_db_session)
):
    return RoleService.create_role(db=db, role_data=role_data)


@router.put(
    "",
    summary="更新角色",
    description="更新角色信息，可同时修改菜单权限"
)
async def update_role(
    role_data: RoleUpdate,
    db: Session = Depends(get_db_session)
):
    return RoleService.update_role(db=db, role_data=role_data)


@router.delete(
    "/{role_id}",
    summary="删除角色",
    description="删除指定角色"
)
async def delete_role(
    role_id: int,
    db: Session = Depends(get_db_session)
):
    return RoleService.delete_role(db=db, role_id=role_id)


@router.put(
    "/changeStatus",
    summary="修改角色状态",
    description="启用或禁用角色"
)
async def change_status(
    data: dict,
    db: Session = Depends(get_db_session)
):
    return RoleService.change_status(db=db, role_id=data.get("roleId"), status=data.get("status"))


@router.put(
    "/assignMenus",
    summary="分配菜单权限",
    description="为角色分配菜单权限"
)
async def assign_menus(
    data: AssignMenusRequest,
    db: Session = Depends(get_db_session)
):
    return RoleService.assign_menus(db=db, role_id=data.roleId, menu_ids=data.menuIds)
