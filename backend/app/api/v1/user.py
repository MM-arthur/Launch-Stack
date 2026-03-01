from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import Optional, List

from app.api.deps import get_db_session, get_current_user_info
from app.schemas.user import UserCreate, UserUpdate, ResetPwdRequest, ChangeStatusRequest, UpdateProfileRequest, UpdatePwdRequest
from app.services import UserService

router = APIRouter(prefix="/system/user", tags=["用户管理"])


@router.get(
    "/list",
    summary="获取用户列表",
    description="分页查询用户列表，支持按用户名、手机号、状态筛选"
)
async def list_users(
    pageNum: int = 1,
    pageSize: int = 10,
    userName: Optional[str] = None,
    phonenumber: Optional[str] = None,
    status: Optional[str] = None,
    db: Session = Depends(get_db_session)
):
    return UserService.get_user_list(
        db=db,
        page_num=pageNum,
        page_size=pageSize,
        username=userName,
        phonenumber=phonenumber,
        status=status
    )


@router.get(
    "/getInfo",
    summary="获取用户信息",
    description="获取当前登录用户的完整信息，包括权限和角色",
    dependencies=[Depends(get_current_user_info)]
)
async def get_info(
    db: Session = Depends(get_db_session),
    current_user: dict = Depends(get_current_user_info)
):
    return UserService.get_info(db=db, current_user=current_user)


@router.get(
    "/profile",
    summary="获取个人信息",
    description="获取当前登录用户的个人资料",
    dependencies=[Depends(get_current_user_info)]
)
async def get_profile(
    db: Session = Depends(get_db_session),
    current_user: dict = Depends(get_current_user_info)
):
    return UserService.get_profile(db=db, current_user=current_user)


@router.get(
    "/{user_id}",
    summary="获取用户详情",
    description="根据用户ID获取用户详细信息"
)
async def get_user(
    user_id: int,
    db: Session = Depends(get_db_session)
):
    return UserService.get_user_by_id(db=db, user_id=user_id)


@router.post(
    "",
    summary="创建用户",
    description="创建新用户，可同时分配角色"
)
async def create_user(
    user_data: UserCreate,
    db: Session = Depends(get_db_session)
):
    return UserService.create_user(db=db, user_data=user_data)


@router.put(
    "",
    summary="更新用户",
    description="更新用户信息，可同时修改角色"
)
async def update_user(
    user_data: UserUpdate,
    db: Session = Depends(get_db_session)
):
    return UserService.update_user(db=db, user_data=user_data)


@router.delete(
    "/{user_ids}",
    summary="删除用户",
    description="批量删除用户，多个用户ID用逗号分隔"
)
async def delete_users(
    user_ids: str,
    db: Session = Depends(get_db_session)
):
    ids = [int(id) for id in user_ids.split(",")]
    return UserService.delete_users(db=db, user_ids=ids)


@router.put(
    "/resetPwd",
    summary="重置密码",
    description="管理员重置指定用户的密码"
)
async def reset_password(
    data: ResetPwdRequest,
    db: Session = Depends(get_db_session)
):
    return UserService.reset_password(db=db, user_id=data.userId, password=data.password)


@router.put(
    "/changeStatus",
    summary="修改用户状态",
    description="启用或禁用用户账号"
)
async def change_status(
    data: ChangeStatusRequest,
    db: Session = Depends(get_db_session)
):
    return UserService.change_status(db=db, user_id=data.userId, status=data.status)


@router.put(
    "/profile",
    summary="更新个人信息",
    description="更新当前登录用户的个人资料",
    dependencies=[Depends(get_current_user_info)]
)
async def update_profile(
    data: UpdateProfileRequest,
    db: Session = Depends(get_db_session),
    current_user: dict = Depends(get_current_user_info)
):
    return UserService.update_profile(db=db, current_user=current_user, data=data.dict(exclude_none=True))


@router.put(
    "/profile/updatePwd",
    summary="修改个人密码",
    description="用户修改自己的密码，需要验证旧密码",
    dependencies=[Depends(get_current_user_info)]
)
async def update_password(
    data: UpdatePwdRequest,
    db: Session = Depends(get_db_session),
    current_user: dict = Depends(get_current_user_info)
):
    return UserService.update_password(
        db=db,
        current_user=current_user,
        old_password=data.oldPassword,
        new_password=data.newPassword
    )
