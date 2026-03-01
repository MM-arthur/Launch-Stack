from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import Optional

from app.api.deps import get_db_session, get_current_user_info
from app.schemas.auth import LoginRequest, RegisterRequest
from app.services import AuthService

router = APIRouter(tags=["认证"])


@router.post(
    "/auth/login",
    summary="用户登录",
    description="通过用户名/GID和密码进行登录，返回JWT令牌",
    responses={
        200: {
            "description": "登录成功",
            "content": {
                "application/json": {
                    "example": {"code": 200, "message": "登录成功", "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."}
                }
            }
        },
        401: {"description": "用户名或密码错误"},
        400: {"description": "验证码错误"}
    }
)
async def login(
    data: LoginRequest,
    db: Session = Depends(get_db_session)
):
    return AuthService.login(
        db=db,
        gid=data.gid,
        password=data.password,
        code=data.code,
        uuid=data.uuid
    )


@router.post(
    "/auth/register",
    summary="用户注册",
    description="注册新用户账号",
    responses={
        201: {"description": "注册成功"},
        400: {"description": "用户名已存在或密码不一致"}
    }
)
async def register(
    data: RegisterRequest,
    db: Session = Depends(get_db_session)
):
    return AuthService.register(
        db=db,
        username=data.username,
        password=data.password,
        confirm_password=data.confirmPassword
    )


@router.delete(
    "/auth/logout",
    summary="用户登出",
    description="退出当前登录状态",
    responses={
        200: {"description": "退出成功"}
    }
)
async def logout():
    return AuthService.logout()


@router.get(
    "/code",
    summary="获取验证码",
    description="获取图形验证码，用于登录验证",
    responses={
        200: {
            "description": "验证码信息",
            "content": {
                "application/json": {
                    "example": {"code": 200, "img": "data:image/png;base64,...", "uuid": "xxx-xxx-xxx"}
                }
            }
        }
    }
)
async def get_captcha():
    return AuthService.get_captcha()
