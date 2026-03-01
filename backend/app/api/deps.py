from fastapi import Depends
from sqlalchemy.orm import Session
from typing import Dict

from app.database import get_db
from app.core.security import get_current_user


def get_db_session(db: Session = Depends(get_db)) -> Session:
    return db


def get_current_user_info(current_user: Dict = Depends(get_current_user)) -> Dict:
    return current_user
