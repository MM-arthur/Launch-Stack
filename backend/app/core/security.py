from datetime import datetime, timedelta
from typing import Optional, List
from jose import JWTError, jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from app.core.config import settings
from app.database import get_db
from app.schemas.user import TokenData

security = HTTPBearer()


def create_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(hours=settings.JWT_EXPIRATION_HOURS)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM)
    return encoded_jwt


def verify_token(token: str) -> Optional[TokenData]:
    try:
        payload = jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=[settings.JWT_ALGORITHM])
        role_ids = payload.get("verifyedUserRoleIds", [])
        if isinstance(role_ids, str):
            role_ids = [int(r) for r in role_ids.split(",") if r]
        
        return TokenData(
            verifyedUserGid=payload.get("verifyedUserGid"),
            verifyedUserName=payload.get("verifyedUserName"),
            verifyedUserEmail=payload.get("verifyedUserEmail"),
            verifyedUserId=payload.get("verifyedUserId"),
            verifyedUserRoleIds=role_ids
        )
    except JWTError:
        return None


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
) -> dict:
    token = credentials.credentials
    token_data = verify_token(token)
    
    if token_data is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={"code": 401, "message": "无效的令牌"}
        )
    
    return {
        "gid": token_data.verifyedUserGid,
        "userName": token_data.verifyedUserName,
        "userEmail": token_data.verifyedUserEmail,
        "userId": token_data.verifyedUserId,
        "roleIds": token_data.verifyedUserRoleIds
    }
