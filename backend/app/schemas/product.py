from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class ProductCreate(BaseModel):
    product_name: str
    product_code: str
    category: Optional[str] = None
    price: Optional[float] = None
    stock: Optional[int] = 0
    status: Optional[str] = "0"
    description: Optional[str] = None


class ProductUpdate(BaseModel):
    product_id: int
    product_name: Optional[str] = None
    product_code: Optional[str] = None
    category: Optional[str] = None
    price: Optional[float] = None
    stock: Optional[int] = None
    status: Optional[str] = None
    description: Optional[str] = None


class ProductResponse(BaseModel):
    product_id: int
    product_name: str
    product_code: str
    category: Optional[str] = None
    price: Optional[float] = None
    stock: Optional[int] = None
    status: Optional[str] = None
    description: Optional[str] = None
    create_time: Optional[datetime] = None
    update_time: Optional[datetime] = None

    class Config:
        from_attributes = True
