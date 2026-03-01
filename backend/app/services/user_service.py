from typing import Dict, Any, List, Optional
from sqlalchemy.orm import Session
import bcrypt

from app.repositories.user_repo import (
    UserRepository, UserRoleRepository,
    RoleRepository, RoleMenuRepository
)
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate
from app.core.exceptions import raise_not_found, raise_bad_request


class UserService:
    @staticmethod
    def user_to_dict(db: Session, user: User) -> dict:
        roles = UserRoleRepository.find_roles_by_user_id(db, user.user_id)
        role_ids = [r.role_id for r in roles]
        
        return {
            "userId": user.user_id,
            "userName": user.user_name,
            "nickName": user.nick_name,
            "email": user.email,
            "phonenumber": user.phonenumber,
            "sex": user.sex,
            "avatar": user.avatar,
            "status": user.status,
            "createTime": user.create_time,
            "gid": user.gid,
            "department": user.department,
            "roleIds": role_ids,
            "remark": user.remark
        }

    @staticmethod
    def get_user_list(
        db: Session,
        page_num: int = 1,
        page_size: int = 10,
        username: str = None,
        phonenumber: str = None,
        status: str = None
    ) -> Dict[str, Any]:
        skip = (page_num - 1) * page_size
        
        users = UserRepository.find_all_active(
            db, skip=skip, limit=page_size,
            username=username, phonenumber=phonenumber, status=status
        )
        
        total = UserRepository.count_active(
            db, username=username, phonenumber=phonenumber, status=status
        )
        
        return {
            "code": 200,
            "message": "成功",
            "rows": [UserService.user_to_dict(db, u) for u in users],
            "total": total
        }

    @staticmethod
    def get_user_by_id(db: Session, user_id: int) -> Dict[str, Any]:
        user = UserRepository.find_by_id(db, user_id)
        if not user:
            raise_not_found("用户不存在")
        
        return {
            "code": 200,
            "message": "成功",
            "data": UserService.user_to_dict(db, user)
        }

    @staticmethod
    def create_user(db: Session, user_data: UserCreate) -> Dict[str, Any]:
        existing = UserRepository.find_by_username(db, user_data.user_name)
        if existing:
            raise_bad_request("用户名已存在")
        
        hashed_password = bcrypt.hashpw(
            (user_data.password or "123456").encode('utf-8'),
            bcrypt.gensalt()
        ).decode('utf-8')
        
        user = User(
            user_name=user_data.user_name,
            nick_name=user_data.nick_name or user_data.user_name,
            password=hashed_password,
            email=user_data.email,
            phonenumber=user_data.phonenumber,
            sex=user_data.sex,
            status=user_data.status or "0",
            del_flag="0",
            gid=user_data.gid,
            department=user_data.department,
            remark=user_data.remark
        )
        
        user = UserRepository.create(db, user)
        
        if user_data.role_ids:
            UserRoleRepository.assign_roles(db, user.user_id, user_data.role_ids)
        
        return {"code": 200, "message": "成功", "data": {"userId": user.user_id}}

    @staticmethod
    def update_user(db: Session, user_data: UserUpdate) -> Dict[str, Any]:
        user = UserRepository.find_by_id(db, user_data.user_id)
        if not user:
            raise_not_found("用户不存在")
        
        if user_data.user_name:
            user.user_name = user_data.user_name
        if user_data.nick_name:
            user.nick_name = user_data.nick_name
        if user_data.email:
            user.email = user_data.email
        if user_data.phonenumber:
            user.phonenumber = user_data.phonenumber
        if user_data.sex:
            user.sex = user_data.sex
        if user_data.status:
            user.status = user_data.status
        if user_data.gid:
            user.gid = user_data.gid
        if user_data.department:
            user.department = user_data.department
        if user_data.remark:
            user.remark = user_data.remark
        
        UserRepository.update(db, user)
        
        if user_data.role_ids is not None:
            UserRoleRepository.assign_roles(db, user.user_id, user_data.role_ids)
        
        return {"code": 200, "message": "成功"}

    @staticmethod
    def delete_users(db: Session, user_ids: List[int]) -> Dict[str, Any]:
        for user_id in user_ids:
            UserRoleRepository.delete_by_user_id(db, user_id)
        UserRepository.soft_delete(db, user_ids)
        return {"code": 200, "message": "成功"}

    @staticmethod
    def reset_password(db: Session, user_id: int, password: str) -> Dict[str, Any]:
        hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
        UserRepository.update_password(db, user_id, hashed_password)
        return {"code": 200, "message": "成功"}

    @staticmethod
    def change_status(db: Session, user_id: int, status: str) -> Dict[str, Any]:
        UserRepository.update_status(db, user_id, status)
        return {"code": 200, "message": "成功"}

    @staticmethod
    def get_profile(db: Session, current_user: dict) -> Dict[str, Any]:
        user = UserRepository.find_by_id(db, current_user["userId"])
        if not user:
            raise_not_found("用户不存在")
        
        return {
            "code": 200,
            "message": "成功",
            "data": UserService.user_to_dict(db, user)
        }

    @staticmethod
    def update_profile(db: Session, current_user: dict, data: dict) -> Dict[str, Any]:
        user = UserRepository.find_by_id(db, current_user["userId"])
        if not user:
            raise_not_found("用户不存在")
        
        if data.get("nickName"):
            user.nick_name = data["nickName"]
        if data.get("phonenumber"):
            user.phonenumber = data["phonenumber"]
        if data.get("email"):
            user.email = data["email"]
        if data.get("sex"):
            user.sex = data["sex"]
        
        UserRepository.update(db, user)
        return {"code": 200, "message": "成功"}

    @staticmethod
    def update_password(db: Session, current_user: dict, old_password: str, new_password: str) -> Dict[str, Any]:
        user = UserRepository.find_by_id(db, current_user["userId"])
        if not user:
            raise_not_found("用户不存在")
        
        if not bcrypt.checkpw(old_password.encode('utf-8'), user.password.encode('utf-8')):
            raise_bad_request("旧密码错误")
        
        hashed_password = bcrypt.hashpw(new_password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
        user.password = hashed_password
        UserRepository.update(db, user)
        
        return {"code": 200, "message": "成功"}

    @staticmethod
    def get_info(db: Session, current_user: dict) -> Dict[str, Any]:
        user = UserRepository.find_by_id(db, current_user["userId"])
        if not user:
            raise_not_found("用户不存在")
        
        roles = UserRoleRepository.find_roles_by_user_id(db, user.user_id)
        role_keys = [r.role_key for r in roles]
        
        role_ids = current_user.get("roleIds", [])
        menus = RoleMenuRepository.find_menus_by_role_ids(db, role_ids)
        permissions = [m.perms for m in menus if m.perms]
        
        return {
            "code": 200,
            "message": "成功",
            "data": {
                "user": UserService.user_to_dict(db, user),
                "roles": role_keys if role_keys else ["default"],
                "permissions": permissions
            }
        }
