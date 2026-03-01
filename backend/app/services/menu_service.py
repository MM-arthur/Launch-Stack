from typing import Dict, Any, List
from sqlalchemy.orm import Session

from app.repositories.user_repo import MenuRepository, RoleMenuRepository
from app.models.menu import Menu


class MenuService:
    @staticmethod
    def build_menu_tree(menus: List[Menu], parent_id: int = 0) -> List[dict]:
        result = []
        for menu in menus:
            if menu.parent_id == parent_id:
                children = MenuService.build_menu_tree(menus, menu.menu_id)
                menu_dict = {
                    "menuId": menu.menu_id,
                    "menuName": menu.menu_name,
                    "parentId": menu.parent_id,
                    "orderNum": menu.order_num,
                    "path": menu.path,
                    "component": menu.component,
                    "query": menu.query,
                    "routeName": menu.route_name,
                    "isFrame": menu.is_frame,
                    "isCache": menu.is_cache,
                    "menuType": menu.menu_type,
                    "visible": menu.visible,
                    "status": menu.status,
                    "perms": menu.perms,
                    "icon": menu.icon,
                    "createTime": menu.create_time.isoformat() if menu.create_time else None,
                }
                if children:
                    menu_dict["children"] = children
                result.append(menu_dict)
        return result

    @staticmethod
    def build_router_tree(menus: List[Menu], parent_id: int = 0) -> List[dict]:
        result = []
        for menu in menus:
            if menu.parent_id == parent_id and menu.menu_type != "F":
                children = MenuService.build_router_tree(menus, menu.menu_id)
                is_root = menu.parent_id == 0
                
                if is_root and menu.menu_type == "C":
                    router_dict = {
                        "name": menu.route_name or menu.path.capitalize(),
                        "path": "/" + menu.path,
                        "component": menu.component or menu.path + "/index",
                        "meta": {
                            "title": menu.menu_name,
                            "icon": menu.icon,
                            "noCache": menu.is_cache == 1,
                            "link": None
                        }
                    }
                else:
                    router_dict = {
                        "name": menu.route_name or (menu.path.capitalize() if menu.path else ""),
                        "path": "/" + menu.path if is_root else menu.path,
                        "hidden": menu.visible == "1",
                        "redirect": "noRedirect" if menu.menu_type == "M" and children else None,
                        "component": "Layout" if is_root and menu.menu_type == "M" else (menu.component if menu.component else None),
                        "alwaysShow": True if menu.menu_type == "M" else None,
                        "meta": {
                            "title": menu.menu_name,
                            "icon": menu.icon,
                            "noCache": menu.is_cache == 1,
                            "link": None
                        }
                    }
                
                if children:
                    router_dict["children"] = children
                result.append(router_dict)
        return result

    @staticmethod
    def get_routers(db: Session, role_ids: List[int]) -> Dict[str, Any]:
        menus = RoleMenuRepository.find_menus_by_role_ids(db, role_ids)
        routers = MenuService.build_router_tree(menus)
        
        return {
            "code": 200,
            "message": "成功",
            "data": routers
        }

    @staticmethod
    def get_menu_list(db: Session, menu_name: str = None, status: str = None) -> Dict[str, Any]:
        menus = MenuRepository.find_all_active(db, status=status)
        
        if menu_name:
            menus = [m for m in menus if menu_name.lower() in m.menu_name.lower()]
        
        menu_tree = MenuService.build_menu_tree(menus)
        
        return {
            "code": 200,
            "message": "成功",
            "data": menu_tree
        }

    @staticmethod
    def get_menu_by_id(db: Session, menu_id: int) -> Dict[str, Any]:
        menu = MenuRepository.find_by_id(db, menu_id)
        if not menu:
            return {"code": 404, "message": "菜单不存在"}
        
        return {
            "code": 200,
            "message": "成功",
            "data": {
                "menuId": menu.menu_id,
                "menuName": menu.menu_name,
                "parentId": menu.parent_id,
                "orderNum": menu.order_num,
                "path": menu.path,
                "component": menu.component,
                "query": menu.query,
                "routeName": menu.route_name,
                "isFrame": menu.is_frame,
                "isCache": menu.is_cache,
                "menuType": menu.menu_type,
                "visible": menu.visible,
                "status": menu.status,
                "perms": menu.perms,
                "icon": menu.icon
            }
        }
