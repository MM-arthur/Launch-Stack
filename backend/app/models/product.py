from sqlalchemy import Column, Integer, String, Float, DateTime, Text
from datetime import datetime

from app.database import Base


class Product(Base):
    __tablename__ = "sys_product"

    product_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    product_name = Column(String(100), nullable=False)
    product_code = Column(String(50), unique=True, index=True)
    category = Column(String(50))
    price = Column(Float, default=0)
    stock = Column(Integer, default=0)
    status = Column(String(1), default="0")
    description = Column(Text)
    create_by = Column(String(64))
    create_time = Column(DateTime, default=datetime.now)
    update_by = Column(String(64))
    update_time = Column(DateTime, onupdate=datetime.now)
