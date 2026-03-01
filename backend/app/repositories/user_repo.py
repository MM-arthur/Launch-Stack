from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.models.user import User
from app.models.role import Role
from app.models.menu import Menu
from app.models.user_role import UserRole
from app.models.role_menu import RoleMenu


class UserRepository:
    @staticmethod
    def find_by_id(db: Session, user_id: int) -> Optional[User]:
        return db.query(User).filter(User.user_id == user_id).first()

    @staticmethod
    def find_by_gid(db: Session, gid: str) -> Optional[User]:
        return db.query(User).filter(User.gid == gid).first()

    @staticmethod
    def find_by_username(db: Session, username: str) -> Optional[User]:
        return db.query(User).filter(User.user_name == username).first()

    @staticmethod
    def find_by_username_or_gid(db: Session, identifier: str) -> Optional[User]:
        return db.query(User).filter(
            or_(User.user_name == identifier, User.gid == identifier)
        ).first()

    @staticmethod
    def find_all_active(
        db: Session, 
        skip: int = 0, 
        limit: int = 10,
        username: str = None,
        phonenumber: str = None,
        status: str = None
    ) -> List[User]:
        query = db.query(User).filter(User.del_flag == "0")
        
        if username:
            query = query.filter(User.user_name.like(f"%{username}%"))
        if phonenumber:
            query = query.filter(User.phonenumber.like(f"%{phonenumber}%"))
        if status:
            query = query.filter(User.status == status)
        
        return query.order_by(User.create_time.desc()).offset(skip).limit(limit).all()

    @staticmethod
    def count_active(
        db: Session,
        username: str = None,
        phonenumber: str = None,
        status: str = None
    ) -> int:
        query = db.query(User).filter(User.del_flag == "0")
        
        if username:
            query = query.filter(User.user_name.like(f"%{username}%"))
        if phonenumber:
            query = query.filter(User.phonenumber.like(f"%{phonenumber}%"))
        if status:
            query = query.filter(User.status == status)
        
        return query.count()

    @staticmethod
    def create(db: Session, user: User) -> User:
        db.add(user)
        db.commit()
        db.refresh(user)
        return user

    @staticmethod
    def update(db: Session, user: User) -> User:
        db.commit()
        db.refresh(user)
        return user

    @staticmethod
    def soft_delete(db: Session, user_ids: List[int]) -> int:
        result = db.query(User).filter(User.user_id.in_(user_ids)).update(
            {"del_flag": "1"}, synchronize_session=False
        )
        db.commit()
        return result

    @staticmethod
    def update_password(db: Session, user_id: int, hashed_password: str) -> int:
        result = db.query(User).filter(User.user_id == user_id).update(
            {"password": hashed_password}
        )
        db.commit()
        return result

    @staticmethod
    def update_status(db: Session, user_id: int, status: str) -> int:
        result = db.query(User).filter(User.user_id == user_id).update({"status": status})
        db.commit()
        return result

    @staticmethod
    def count_all(db: Session) -> int:
        return db.query(User).count()


class UserRoleRepository:
    @staticmethod
    def find_roles_by_user_id(db: Session, user_id: int) -> List[Role]:
        return db.query(Role).join(
            UserRole, Role.role_id == UserRole.role_id
        ).filter(UserRole.user_id == user_id).all()

    @staticmethod
    def find_role_ids_by_user_id(db: Session, user_id: int) -> List[int]:
        roles = db.query(UserRole.role_id).filter(UserRole.user_id == user_id).all()
        return [r[0] for r in roles]

    @staticmethod
    def assign_roles(db: Session, user_id: int, role_ids: List[int]) -> None:
        db.query(UserRole).filter(UserRole.user_id == user_id).delete()
        for role_id in role_ids:
            db.add(UserRole(user_id=user_id, role_id=role_id))
        db.commit()

    @staticmethod
    def delete_by_user_id(db: Session, user_id: int) -> int:
        result = db.query(UserRole).filter(UserRole.user_id == user_id).delete()
        db.commit()
        return result

    @staticmethod
    def delete_by_role_id(db: Session, role_id: int) -> int:
        result = db.query(UserRole).filter(UserRole.role_id == role_id).delete()
        db.commit()
        return result


class RoleRepository:
    @staticmethod
    def find_by_id(db: Session, role_id: int) -> Optional[Role]:
        return db.query(Role).filter(Role.role_id == role_id).first()

    @staticmethod
    def find_by_key(db: Session, role_key: str) -> Optional[Role]:
        return db.query(Role).filter(Role.role_key == role_key).first()

    @staticmethod
    def find_by_ids(db: Session, role_ids: List[int]) -> List[Role]:
        return db.query(Role).filter(Role.role_id.in_(role_ids)).all()

    @staticmethod
    def find_all_active(
        db: Session,
        skip: int = 0,
        limit: int = 10,
        role_name: str = None,
        role_key: str = None,
        status: str = None
    ) -> List[Role]:
        query = db.query(Role).filter(Role.del_flag == "0")
        
        if role_name:
            query = query.filter(Role.role_name.like(f"%{role_name}%"))
        if role_key:
            query = query.filter(Role.role_key.like(f"%{role_key}%"))
        if status:
            query = query.filter(Role.status == status)
        
        return query.order_by(Role.role_sort).offset(skip).limit(limit).all()

    @staticmethod
    def count_active(
        db: Session,
        role_name: str = None,
        role_key: str = None,
        status: str = None
    ) -> int:
        query = db.query(Role).filter(Role.del_flag == "0")
        
        if role_name:
            query = query.filter(Role.role_name.like(f"%{role_name}%"))
        if role_key:
            query = query.filter(Role.role_key.like(f"%{role_key}%"))
        if status:
            query = query.filter(Role.status == status)
        
        return query.count()

    @staticmethod
    def create(db: Session, role: Role) -> Role:
        db.add(role)
        db.commit()
        db.refresh(role)
        return role

    @staticmethod
    def update(db: Session, role: Role) -> Role:
        db.commit()
        db.refresh(role)
        return role

    @staticmethod
    def soft_delete(db: Session, role_id: int) -> int:
        result = db.query(Role).filter(Role.role_id == role_id).update({"del_flag": "1"})
        db.commit()
        return result

    @staticmethod
    def count_all(db: Session) -> int:
        return db.query(Role).count()

    @staticmethod
    def find_all_for_select(db: Session) -> List[Role]:
        return db.query(Role).filter(Role.del_flag == "0").all()


class RoleMenuRepository:
    @staticmethod
    def find_menus_by_role_id(db: Session, role_id: int) -> List[Menu]:
        return db.query(Menu).join(
            RoleMenu, Menu.menu_id == RoleMenu.menu_id
        ).filter(RoleMenu.role_id == role_id, Menu.status == "0").all()

    @staticmethod
    def find_menu_ids_by_role_id(db: Session, role_id: int) -> List[int]:
        menus = db.query(RoleMenu.menu_id).filter(RoleMenu.role_id == role_id).all()
        return [m[0] for m in menus]

    @staticmethod
    def find_menus_by_role_ids(db: Session, role_ids: List[int]) -> List[Menu]:
        return db.query(Menu).join(
            RoleMenu, Menu.menu_id == RoleMenu.menu_id
        ).filter(RoleMenu.role_id.in_(role_ids), Menu.status == "0").distinct().all()

    @staticmethod
    def assign_menus(db: Session, role_id: int, menu_ids: List[int]) -> None:
        db.query(RoleMenu).filter(RoleMenu.role_id == role_id).delete()
        for menu_id in menu_ids:
            db.add(RoleMenu(role_id=role_id, menu_id=menu_id))
        db.commit()

    @staticmethod
    def delete_by_role_id(db: Session, role_id: int) -> int:
        result = db.query(RoleMenu).filter(RoleMenu.role_id == role_id).delete()
        db.commit()
        return result

    @staticmethod
    def delete_by_menu_id(db: Session, menu_id: int) -> int:
        result = db.query(RoleMenu).filter(RoleMenu.menu_id == menu_id).delete()
        db.commit()
        return result


class MenuRepository:
    @staticmethod
    def find_by_id(db: Session, menu_id: int) -> Optional[Menu]:
        return db.query(Menu).filter(Menu.menu_id == menu_id).first()

    @staticmethod
    def find_all_active(db: Session, status: str = None) -> List[Menu]:
        query = db.query(Menu)
        if status:
            query = query.filter(Menu.status == status)
        return query.order_by(Menu.order_num).all()

    @staticmethod
    def create(db: Session, menu: Menu) -> Menu:
        db.add(menu)
        db.commit()
        db.refresh(menu)
        return menu

    @staticmethod
    def count_all(db: Session) -> int:
        return db.query(Menu).count()
