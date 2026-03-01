from pydantic import BaseModel
from typing import Optional, List


class RoleCreate(BaseModel):
    role_name: str
    role_key: str
    role_sort: int = 0
    status: Optional[str] = "0"
    menu_ids: Optional[List[int]] = None


class RoleUpdate(BaseModel):
    role_id: int
    role_name: Optional[str] = None
    role_key: Optional[str] = None
    role_sort: Optional[int] = None
    status: Optional[str] = None
    menu_ids: Optional[List[int]] = None


class AssignMenusRequest(BaseModel):
    roleId: int
    menuIds: List[int]
