from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import Optional

from app.api.deps import get_db_session
from app.schemas.product import ProductCreate, ProductUpdate
from app.services import ProductService

router = APIRouter(prefix="/system/product", tags=["产品管理-示例模板"])


@router.get(
    "/list",
    summary="获取产品列表",
    description="分页查询产品列表，支持按产品名称、分类、状态筛选"
)
async def list_products(
    pageNum: int = 1,
    pageSize: int = 10,
    productName: Optional[str] = None,
    category: Optional[str] = None,
    status: Optional[str] = None,
    db: Session = Depends(get_db_session)
):
    return ProductService.get_product_list(
        db=db,
        page_num=pageNum,
        page_size=pageSize,
        product_name=productName,
        category=category,
        status=status
    )


@router.get(
    "/categories",
    summary="获取产品分类",
    description="获取所有产品分类选项"
)
async def get_categories(
    db: Session = Depends(get_db_session)
):
    return ProductService.get_categories(db=db)


@router.get(
    "/{product_id}",
    summary="获取产品详情",
    description="根据产品ID获取产品详细信息"
)
async def get_product(
    product_id: int,
    db: Session = Depends(get_db_session)
):
    return ProductService.get_product_by_id(db=db, product_id=product_id)


@router.post(
    "",
    summary="创建产品",
    description="创建新产品"
)
async def create_product(
    product_data: ProductCreate,
    db: Session = Depends(get_db_session)
):
    return ProductService.create_product(db=db, product_data=product_data)


@router.put(
    "",
    summary="更新产品",
    description="更新产品信息"
)
async def update_product(
    product_data: ProductUpdate,
    db: Session = Depends(get_db_session)
):
    return ProductService.update_product(db=db, product_data=product_data)


@router.delete(
    "/{product_ids}",
    summary="删除产品",
    description="批量删除产品，多个产品ID用逗号分隔"
)
async def delete_products(
    product_ids: str,
    db: Session = Depends(get_db_session)
):
    ids = [int(id) for id in product_ids.split(",")]
    return ProductService.delete_products(db=db, product_ids=ids)


@router.put(
    "/changeStatus",
    summary="修改产品状态",
    description="启用或停用产品"
)
async def change_status(
    data: dict,
    db: Session = Depends(get_db_session)
):
    return ProductService.change_status(
        db=db,
        product_id=data.get("productId"),
        status=data.get("status")
    )
