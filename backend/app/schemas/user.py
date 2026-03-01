from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class TokenData(BaseModel):
    verifyedUserGid: Optional[str] = None
    verifyedUserName: Optional[str] = None
    verifyedUserEmail: Optional[str] = None
    verifyedUserId: Optional[int] = None
    verifyedUserRoleIds: List[int] = []


class UserCreate(BaseModel):
    user_name: str
    nick_name: Optional[str] = None
    password: Optional[str] = None
    email: Optional[str] = None
    phonenumber: Optional[str] = None
    sex: Optional[str] = None
    status: Optional[str] = None
    gid: Optional[str] = None
    department: Optional[str] = None
    role_ids: Optional[List[int]] = None
    remark: Optional[str] = None


class UserUpdate(BaseModel):
    user_id: int
    user_name: Optional[str] = None
    nick_name: Optional[str] = None
    email: Optional[str] = None
    phonenumber: Optional[str] = None
    sex: Optional[str] = None
    status: Optional[str] = None
    gid: Optional[str] = None
    department: Optional[str] = None
    role_ids: Optional[List[int]] = None
    remark: Optional[str] = None


class ResetPwdRequest(BaseModel):
    userId: int
    password: str


class ChangeStatusRequest(BaseModel):
    userId: int
    status: str


class UpdateProfileRequest(BaseModel):
    nickName: Optional[str] = None
    phonenumber: Optional[str] = None
    email: Optional[str] = None
    sex: Optional[str] = None


class UpdatePwdRequest(BaseModel):
    oldPassword: str
    newPassword: str
