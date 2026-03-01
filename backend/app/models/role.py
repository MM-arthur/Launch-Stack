from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

from app.database import Base


class Role(Base):
    __tablename__ = "sys_role"

    role_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    role_name = Column(String(30))
    role_key = Column(String(100))
    role_sort = Column(Integer, default=0)
    data_scope = Column(String(1), default="1")
    menu_check_strictly = Column(Integer, default=1)
    dept_check_strictly = Column(Integer, default=1)
    status = Column(String(1), default="0")
    del_flag = Column(String(1), default="0")
    create_by = Column(String(64))
    create_time = Column(DateTime, default=datetime.now)
    update_by = Column(String(64))
    update_time = Column(DateTime)
    remark = Column(String(500))
