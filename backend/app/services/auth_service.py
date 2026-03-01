from typing import Optional, Dict, Any
from sqlalchemy.orm import Session
import bcrypt

from app.repositories.user_repo import UserRepository, UserRoleRepository
from app.models.user import User
from app.core.exceptions import raise_unauthorized, raise_bad_request
from app.core.security import create_token
from app.core.captcha import captcha_service


class AuthService:
    @staticmethod
    def login(db: Session, gid: str, password: str, code: str = None, uuid: str = None) -> Dict[str, Any]:
        if uuid and code:
            if not captcha_service.verify(uuid, code):
                raise_bad_request("验证码错误")
        
        user = UserRepository.find_by_username_or_gid(db, gid)
        
        if not user:
            raise_unauthorized("用户不存在")
        
        if not user.password:
            raise_unauthorized("请注册")
        
        if not bcrypt.checkpw(password.encode('utf-8'), user.password.encode('utf-8')):
            raise_unauthorized("密码错误")
        
        roles = UserRoleRepository.find_roles_by_user_id(db, user.user_id)
        role_ids = [r.role_id for r in roles]
        
        token = create_token({
            "verifyedUserGid": user.gid or user.user_name,
            "verifyedUserName": user.nick_name or user.user_name,
            "verifyedUserEmail": user.email,
            "verifyedUserId": user.user_id,
            "verifyedUserRoleIds": role_ids
        })
        
        return {
            "code": 200,
            "message": "登录成功",
            "token": token
        }

    @staticmethod
    def register(db: Session, username: str, password: str, confirm_password: str) -> Dict[str, Any]:
        if not username or not password or not confirm_password:
            raise_bad_request("请输入必填项")
        
        if password != confirm_password:
            raise_bad_request("两次输入的密码不一致")
        
        existing = UserRepository.find_by_username(db, username)
        if existing:
            raise_bad_request("用户名已存在")
        
        hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
        
        user = User(
            user_name=username,
            nick_name=username,
            password=hashed_password,
            status="0",
            del_flag="0"
        )
        
        UserRepository.create(db, user)
        
        return {"code": 201, "message": "注册成功"}

    @staticmethod
    def logout() -> Dict[str, Any]:
        return {"code": 200, "message": "退出成功"}

    @staticmethod
    def get_captcha() -> Dict[str, Any]:
        return captcha_service.generate()
