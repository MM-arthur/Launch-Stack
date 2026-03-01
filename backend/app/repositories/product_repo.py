from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.product import Product


class ProductRepository:
    @staticmethod
    def find_all(db: Session) -> List[Product]:
        return db.query(Product).all()
    
    @staticmethod
    def find_by_id(db: Session, product_id: int) -> Optional[Product]:
        return db.query(Product).filter(Product.product_id == product_id).first()
    
    @staticmethod
    def find_by_code(db: Session, product_code: str) -> Optional[Product]:
        return db.query(Product).filter(Product.product_code == product_code).first()
    
    @staticmethod
    def find_with_pagination(
        db: Session,
        page_num: int,
        page_size: int,
        product_name: Optional[str] = None,
        category: Optional[str] = None,
        status: Optional[str] = None
    ) -> tuple:
        query = db.query(Product)
        
        if product_name:
            query = query.filter(Product.product_name.like(f"%{product_name}%"))
        if category:
            query = query.filter(Product.category == category)
        if status:
            query = query.filter(Product.status == status)
        
        total = query.count()
        products = query.offset((page_num - 1) * page_size).limit(page_size).all()
        
        return products, total
    
    @staticmethod
    def create(db: Session, product: Product) -> Product:
        db.add(product)
        db.commit()
        db.refresh(product)
        return product
    
    @staticmethod
    def update(db: Session, product: Product) -> Product:
        db.commit()
        db.refresh(product)
        return product
    
    @staticmethod
    def delete(db: Session, product_id: int) -> bool:
        product = ProductRepository.find_by_id(db, product_id)
        if product:
            db.delete(product)
            db.commit()
            return True
        return False
    
    @staticmethod
    def delete_batch(db: Session, product_ids: List[int]) -> int:
        count = db.query(Product).filter(Product.product_id.in_(product_ids)).delete(synchronize_session=False)
        db.commit()
        return count
