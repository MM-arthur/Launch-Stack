from sqlalchemy import Column, Integer, ForeignKey, DateTime, String
from datetime import datetime

from app.database import Base


class RoleMenu(Base):
    __tablename__ = "sys_role_menu"

    role_id = Column(Integer, ForeignKey("sys_role.role_id"), primary_key=True)
    menu_id = Column(Integer, ForeignKey("sys_menu.menu_id"), primary_key=True)
    create_time = Column(DateTime, default=datetime.now)
