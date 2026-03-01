from pydantic import BaseModel
from typing import Optional, List


class LoginRequest(BaseModel):
    gid: str
    password: str
    code: Optional[str] = None
    uuid: Optional[str] = None


class RegisterRequest(BaseModel):
    username: str
    password: str
    confirmPassword: str
