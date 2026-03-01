from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.openapi.utils import get_openapi
from fastapi.responses import JSONResponse
import traceback

from app.core.config import settings
from app.api.v1 import api_router
from app.database import engine, SessionLocal
from app.models import Base
from app.models.user import User
from app.models.role import Role
from app.models.menu import Menu
from app.models.user_role import UserRole
from app.models.role_menu import RoleMenu
from app.models.product import Product


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    try:
        role_count = db.query(Role).count()
        if role_count == 0:
            roles = [
                Role(role_name="超级管理员", role_key="admin", role_sort=1, status="0", del_flag="0"),
                Role(role_name="普通用户", role_key="common", role_sort=2, status="0", del_flag="0"),
                Role(role_name="访客", role_key="guest", role_sort=3, status="0", del_flag="0")
            ]
            db.add_all(roles)
            db.commit()
            print("Default roles created")

        menu_count = db.query(Menu).count()
        existing_menus = db.query(Menu).all()
        need_reinit = False
        if menu_count == 0:
            need_reinit = True
        elif menu_count < 9:
            need_reinit = True
            for menu in existing_menus:
                db.delete(menu)
            db.commit()
            print("Old menus deleted, reinitializing...")
        
        if need_reinit:
            menus = [
                Menu(menu_name="首页", parent_id=0, order_num=0, path="dashboard", icon="HomeFilled", component="dashboard/index", route_name="Dashboard", menu_type="C", perms="", status="0"),
                Menu(menu_name="系统管理", parent_id=0, order_num=1, path="system", icon="Setting", route_name="System", menu_type="M", status="0"),
                Menu(menu_name="用户管理", parent_id=2, order_num=1, path="user", component="system/user/index", route_name="User", menu_type="C", perms="system:user:list", status="0"),
                Menu(menu_name="角色管理", parent_id=2, order_num=2, path="role", component="system/role/index", route_name="Role", menu_type="C", perms="system:role:list", status="0"),
                Menu(menu_name="菜单管理", parent_id=2, order_num=3, path="menu", component="system/menu/index", route_name="Menu", menu_type="C", perms="system:menu:list", status="0"),
                Menu(menu_name="生产管理", parent_id=0, order_num=2, path="production", icon="Monitor", route_name="Production", menu_type="M", status="0"),
                Menu(menu_name="产品管理", parent_id=6, order_num=1, path="product", component="production/product/index", route_name="Product", menu_type="C", perms="production:product:list", status="0"),
                Menu(menu_name="AI助手", parent_id=0, order_num=3, path="ai", icon="ChatDotRound", route_name="AI", menu_type="M", status="0"),
                Menu(menu_name="智能对话", parent_id=8, order_num=1, path="chat", component="ai/chat/index", route_name="AIChat", menu_type="C", perms="ai:chat:list", status="0"),
            ]
            db.add_all(menus)
            db.commit()
            print("Default menus created")
            
            admin_role = db.query(Role).filter(Role.role_key == "admin").first()
            if admin_role:
                db.query(RoleMenu).filter(RoleMenu.role_id == admin_role.role_id).delete()
                for menu in menus:
                    db.add(RoleMenu(role_id=admin_role.role_id, menu_id=menu.menu_id))
                db.commit()
                print("Admin role menus updated")

        user_count = db.query(User).count()
        if user_count == 0:
            import bcrypt
            hashed_password = bcrypt.hashpw("admin123".encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
            admin_user = User(
                user_name="admin",
                nick_name="管理员",
                password=hashed_password,
                status="0",
                del_flag="0"
            )
            db.add(admin_user)
            db.commit()
            db.refresh(admin_user)
            
            admin_role = db.query(Role).filter(Role.role_key == "admin").first()
            if admin_role:
                db.add(UserRole(user_id=admin_user.user_id, role_id=admin_role.role_id))
                db.commit()
            
            all_menus = db.query(Menu).all()
            if admin_role:
                for menu in all_menus:
                    db.add(RoleMenu(role_id=admin_role.role_id, menu_id=menu.menu_id))
                db.commit()
            
            print("Default admin user created with admin role")

        product_count = db.query(Product).count()
        if product_count == 0:
            products = [
                Product(product_name="智能手机", product_code="PHONE001", category="电子产品", price=2999.00, stock=100, status="0", description="高性能智能手机"),
                Product(product_name="笔记本电脑", product_code="LAPTOP001", category="电子产品", price=5999.00, stock=50, status="0", description="轻薄笔记本电脑"),
                Product(product_name="无线耳机", product_code="EARPHONE001", category="电子产品", price=299.00, stock=200, status="0", description="降噪无线耳机"),
                Product(product_name="休闲T恤", product_code="TSHIRT001", category="服装", price=99.00, stock=500, status="0", description="纯棉休闲T恤"),
                Product(product_name="牛仔裤", product_code="JEANS001", category="服装", price=199.00, stock=300, status="0", description="修身牛仔裤"),
                Product(product_name="有机牛奶", product_code="MILK001", category="食品", price=15.00, stock=1000, status="0", description="有机纯牛奶"),
                Product(product_name="进口零食", product_code="SNACK001", category="食品", price=25.00, stock=800, status="0", description="进口休闲零食")
            ]
            db.add_all(products)
            db.commit()
            print("Default products created")
    finally:
        db.close()
    
    yield
    
    print("Application shutdown")


def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    openapi_schema = get_openapi(
        title=settings.APP_NAME,
        version=settings.APP_VERSION,
        description="""
## 项目框架API文档

这是一个基于FastAPI + Vue的前后端分离项目框架，提供完整的用户权限管理系统。

### 功能模块
- **认证模块**: 用户登录、注册、登出、验证码
- **用户管理**: 用户CRUD、密码重置、状态变更
- **角色管理**: 角色CRUD、权限分配
- **菜单管理**: 动态菜单配置

### 认证方式
使用JWT Bearer Token认证，在请求头中添加：
```
Authorization: Bearer <token>
```

### 默认账号
- 用户名: admin
- 密码: admin123
        """,
        routes=app.routes,
        tags=[
            {"name": "认证", "description": "用户认证相关接口，包括登录、注册、登出等"},
            {"name": "用户管理", "description": "用户信息管理，包括增删改查、密码重置等"},
            {"name": "角色管理", "description": "角色信息管理，包括权限分配等"},
            {"name": "菜单管理", "description": "菜单配置管理，用于动态路由"},
        ],
    )
    openapi_schema["info"]["x-logo"] = {
        "url": "https://fastapi.tiangolo.com/img/logo-margin/logo-teal.png"
    }
    app.openapi_schema = openapi_schema
    return app.openapi_schema


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="项目框架API - FastAPI + Vue前后端分离架构",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    lifespan=lifespan
)
app.openapi = custom_openapi

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api/v1")


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    error_msg = str(exc)
    if settings.DEBUG:
        print(f"Error: {error_msg}")
        print(traceback.format_exc())
    return JSONResponse(
        status_code=500,
        content={"code": 500, "message": error_msg if settings.DEBUG else "服务器内部错误"}
    )


@app.get("/")
async def root():
    return {"message": "Application Backend API", "version": settings.APP_VERSION}


@app.get("/health")
async def health():
    return {"status": "healthy"}
