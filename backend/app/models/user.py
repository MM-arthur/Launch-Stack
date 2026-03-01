from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

from app.database import Base


class User(Base):
    __tablename__ = "sys_user"

    user_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_name = Column(String(30), unique=True, index=True)
    nick_name = Column(String(30))
    email = Column(String(50))
    phonenumber = Column(String(11))
    sex = Column(String(1))
    avatar = Column(String(100))
    password = Column(String(100))
    status = Column(String(1), default="0")
    del_flag = Column(String(1), default="0")
    login_ip = Column(String(128))
    login_date = Column(DateTime)
    create_by = Column(String(64))
    create_time = Column(DateTime, default=datetime.now)
    update_by = Column(String(64))
    update_time = Column(DateTime)
    remark = Column(String(500))
    gid = Column(String(50))
    department = Column(String(100))
