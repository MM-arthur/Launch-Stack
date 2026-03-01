from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

from app.database import Base


class Menu(Base):
    __tablename__ = "sys_menu"

    menu_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    menu_name = Column(String(50))
    parent_id = Column(Integer, default=0)
    order_num = Column(Integer, default=0)
    path = Column(String(200))
    component = Column(String(255))
    query = Column(String(255))
    route_name = Column(String(50))
    is_frame = Column(Integer, default=1)
    is_cache = Column(Integer, default=0)
    menu_type = Column(String(1), default="M")
    visible = Column(String(1), default="0")
    status = Column(String(1), default="0")
    perms = Column(String(100))
    icon = Column(String(100))
    create_by = Column(String(64))
    create_time = Column(DateTime, default=datetime.now)
    update_by = Column(String(64))
    update_time = Column(DateTime)
    remark = Column(String(500))
