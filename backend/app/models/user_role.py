from sqlalchemy import Column, Integer, ForeignKey, DateTime, String
from datetime import datetime

from app.database import Base


class UserRole(Base):
    __tablename__ = "sys_user_role"

    user_id = Column(Integer, ForeignKey("sys_user.user_id"), primary_key=True)
    role_id = Column(Integer, ForeignKey("sys_role.role_id"), primary_key=True)
    create_time = Column(DateTime, default=datetime.now)
