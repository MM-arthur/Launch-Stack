from typing import Dict, Any, Optional
from sqlalchemy.orm import Session

from app.repositories.product_repo import ProductRepository
from app.models.product import Product
from app.core.exceptions import raise_bad_request, raise_not_found


class ProductService:
    @staticmethod
    def get_product_list(
        db: Session,
        page_num: int,
        page_size: int,
        product_name: Optional[str] = None,
        category: Optional[str] = None,
        status: Optional[str] = None
    ) -> Dict[str, Any]:
        products, total = ProductRepository.find_with_pagination(
            db, page_num, page_size, product_name, category, status
        )
        
        return {
            "code": 200,
            "message": "查询成功",
            "rows": [
                {
                    "productId": p.product_id,
                    "productName": p.product_name,
                    "productCode": p.product_code,
                    "category": p.category,
                    "price": p.price,
                    "stock": p.stock,
                    "status": p.status,
                    "description": p.description,
                    "createTime": p.create_time.isoformat() if p.create_time else None,
                    "updateTime": p.update_time.isoformat() if p.update_time else None
                }
                for p in products
            ],
            "total": total
        }
    
    @staticmethod
    def get_product_by_id(db: Session, product_id: int) -> Dict[str, Any]:
        product = ProductRepository.find_by_id(db, product_id)
        if not product:
            raise_not_found("产品不存在")
        
        return {
            "code": 200,
            "message": "查询成功",
            "data": {
                "productId": product.product_id,
                "productName": product.product_name,
                "productCode": product.product_code,
                "category": product.category,
                "price": product.price,
                "stock": product.stock,
                "status": product.status,
                "description": product.description,
                "createTime": product.create_time.isoformat() if product.create_time else None,
                "updateTime": product.update_time.isoformat() if product.update_time else None
            }
        }
    
    @staticmethod
    def create_product(db: Session, product_data) -> Dict[str, Any]:
        existing = ProductRepository.find_by_code(db, product_data.product_code)
        if existing:
            raise_bad_request("产品编码已存在")
        
        product = Product(
            product_name=product_data.product_name,
            product_code=product_data.product_code,
            category=product_data.category,
            price=product_data.price,
            stock=product_data.stock or 0,
            status=product_data.status or "0",
            description=product_data.description
        )
        
        ProductRepository.create(db, product)
        
        return {"code": 200, "message": "新增成功"}
    
    @staticmethod
    def update_product(db: Session, product_data) -> Dict[str, Any]:
        product = ProductRepository.find_by_id(db, product_data.product_id)
        if not product:
            raise_not_found("产品不存在")
        
        if product_data.product_name:
            product.product_name = product_data.product_name
        if product_data.product_code:
            existing = ProductRepository.find_by_code(db, product_data.product_code)
            if existing and existing.product_id != product_data.product_id:
                raise_bad_request("产品编码已存在")
            product.product_code = product_data.product_code
        if product_data.category is not None:
            product.category = product_data.category
        if product_data.price is not None:
            product.price = product_data.price
        if product_data.stock is not None:
            product.stock = product_data.stock
        if product_data.status is not None:
            product.status = product_data.status
        if product_data.description is not None:
            product.description = product_data.description
        
        ProductRepository.update(db, product)
        
        return {"code": 200, "message": "修改成功"}
    
    @staticmethod
    def delete_products(db: Session, product_ids: list) -> Dict[str, Any]:
        count = ProductRepository.delete_batch(db, product_ids)
        return {"code": 200, "message": f"成功删除{count}条数据"}
    
    @staticmethod
    def change_status(db: Session, product_id: int, status: str) -> Dict[str, Any]:
        product = ProductRepository.find_by_id(db, product_id)
        if not product:
            raise_not_found("产品不存在")
        
        product.status = status
        ProductRepository.update(db, product)
        
        return {"code": 200, "message": "状态修改成功"}
    
    @staticmethod
    def get_categories(db: Session) -> Dict[str, Any]:
        products = ProductRepository.find_all(db)
        categories = list(set(p.category for p in products if p.category))
        
        return {
            "code": 200,
            "message": "查询成功",
            "data": [{"label": c, "value": c} for c in sorted(categories)]
        }
