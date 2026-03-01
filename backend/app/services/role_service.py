from typing import Dict, Any, List
from sqlalchemy.orm import Session

from app.repositories.user_repo import RoleRepository, RoleMenuRepository, UserRoleRepository
from app.models.role import Role
from app.schemas.role import RoleCreate, RoleUpdate
from app.core.exceptions import raise_not_found, raise_bad_request


class RoleService:
    @staticmethod
    def role_to_dict(db: Session, role: Role) -> dict:
        menu_ids = RoleMenuRepository.find_menu_ids_by_role_id(db, role.role_id)
        
        return {
            "roleId": role.role_id,
            "roleName": role.role_name,
            "roleKey": role.role_key,
            "roleSort": role.role_sort,
            "status": role.status,
            "createTime": role.create_time,
            "menuIds": menu_ids
        }

    @staticmethod
    def get_role_list(
        db: Session,
        page_num: int = 1,
        page_size: int = 10,
        role_name: str = None,
        role_key: str = None,
        status: str = None
    ) -> Dict[str, Any]:
        skip = (page_num - 1) * page_size
        
        roles = RoleRepository.find_all_active(
            db, skip=skip, limit=page_size,
            role_name=role_name, role_key=role_key, status=status
        )
        
        total = RoleRepository.count_active(
            db, role_name=role_name, role_key=role_key, status=status
        )
        
        return {
            "code": 200,
            "message": "成功",
            "rows": [RoleService.role_to_dict(db, r) for r in roles],
            "total": total
        }

    @staticmethod
    def get_role_by_id(db: Session, role_id: int) -> Dict[str, Any]:
        role = RoleRepository.find_by_id(db, role_id)
        if not role:
            raise_not_found("角色不存在")
        
        return {
            "code": 200,
            "message": "成功",
            "data": RoleService.role_to_dict(db, role)
        }

    @staticmethod
    def create_role(db: Session, role_data: RoleCreate) -> Dict[str, Any]:
        existing = RoleRepository.find_by_key(db, role_data.role_key)
        if existing:
            raise_bad_request("角色标识已存在")
        
        role = Role(
            role_name=role_data.role_name,
            role_key=role_data.role_key,
            role_sort=role_data.role_sort,
            status=role_data.status,
            del_flag="0"
        )
        
        role = RoleRepository.create(db, role)
        
        if role_data.menu_ids:
            RoleMenuRepository.assign_menus(db, role.role_id, role_data.menu_ids)
        
        return {"code": 200, "message": "成功", "data": {"roleId": role.role_id}}

    @staticmethod
    def update_role(db: Session, role_data: RoleUpdate) -> Dict[str, Any]:
        role = RoleRepository.find_by_id(db, role_data.role_id)
        if not role:
            raise_not_found("角色不存在")
        
        if role_data.role_name:
            role.role_name = role_data.role_name
        if role_data.role_key:
            role.role_key = role_data.role_key
        if role_data.role_sort is not None:
            role.role_sort = role_data.role_sort
        if role_data.status:
            role.status = role_data.status
        
        RoleRepository.update(db, role)
        
        if role_data.menu_ids is not None:
            RoleMenuRepository.assign_menus(db, role.role_id, role_data.menu_ids)
        
        return {"code": 200, "message": "成功"}

    @staticmethod
    def delete_role(db: Session, role_id: int) -> Dict[str, Any]:
        role = RoleRepository.find_by_id(db, role_id)
        if not role:
            raise_not_found("角色不存在")
        
        UserRoleRepository.delete_by_role_id(db, role_id)
        RoleMenuRepository.delete_by_role_id(db, role_id)
        RoleRepository.soft_delete(db, role_id)
        
        return {"code": 200, "message": "成功"}

    @staticmethod
    def change_status(db: Session, role_id: int, status: str) -> Dict[str, Any]:
        role = RoleRepository.find_by_id(db, role_id)
        if not role:
            raise_not_found("角色不存在")
        
        role.status = status
        RoleRepository.update(db, role)
        return {"code": 200, "message": "成功"}

    @staticmethod
    def get_option_select(db: Session) -> Dict[str, Any]:
        roles = RoleRepository.find_all_for_select(db)
        return {
            "code": 200,
            "message": "成功",
            "data": [{"roleId": r.role_id, "roleName": r.role_name} for r in roles]
        }

    @staticmethod
    def assign_menus(db: Session, role_id: int, menu_ids: List[int]) -> Dict[str, Any]:
        role = RoleRepository.find_by_id(db, role_id)
        if not role:
            raise_not_found("角色不存在")
        
        RoleMenuRepository.assign_menus(db, role_id, menu_ids)
        return {"code": 200, "message": "成功"}
