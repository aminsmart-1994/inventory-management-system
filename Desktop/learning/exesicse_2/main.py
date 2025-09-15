# main.py
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime

# imports
from database.session import get_db, engine, Base
from services.product_service import ProductService
from services.inventory_service import InventoryService
from api.schemas import ProductCreate, ProductResponse, ProductUpdate, InventoryUpdate

# 📝 مستندات پیشرفته API
app = FastAPI(
    title="Inventory Management System API",
    description="یک سیستم کامل برای مدیریت محصولات و موجودی انبار",
    version="2.0.0",
    contact={
        "name": "تیم پشتیبانی فنی",
        "email": "support@company.com",
    },
    license_info={
        "name": "MIT License",
        "url": "https://opensource.org/licenses/MIT",
    },
    openapi_tags=[
        {
            "name": "products",
            "description": "عملیات مربوط به مدیریت محصولات"
        },
        {
            "name": "inventory", 
            "description": "مدیریت موجودی و انبار"
        },
        {
            "name": "system",
            "description": "وضعیت سیستم و سلامت"
        }
    ]
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ایجاد جداول دیتابیس
Base.metadata.create_all(bind=engine)

@app.get("/", tags=["system"])
async def root():
    return {
        "message": "Welcome to Inventory Management System",
        "version": "2.0.0",
        "docs": "/docs",
        "timestamp": datetime.utcnow().isoformat()
    }

@app.get(
    "/products", 
    response_model=List[ProductResponse],
    tags=["products"],
    summary="دریافت همه محصولات"
)
async def get_products(
    skip: int = 0,
    limit: int = 100,
    category_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    """Get all products with optional filtering"""
    service = ProductService(db)
    products = service.get_all_products(skip, limit, category_id)
    return products

@app.get(
    "/products/{product_id}", 
    response_model=ProductResponse,
    tags=["products"],
    summary="دریافت محصول توسط ID"
)
async def get_product(product_id: int, db: Session = Depends(get_db)):
    """Get product by ID"""
    service = ProductService(db)
    product = service.get_product(product_id)
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    return product

@app.post(
    "/products", 
    response_model=ProductResponse, 
    status_code=status.HTTP_201_CREATED,
    tags=["products"],
    summary="ایجاد محصول جدید"
)
async def create_product(product_data: ProductCreate, db: Session = Depends(get_db)):
    """Create a new product"""
    service = ProductService(db)
    try:
        product = service.create_product(product_data)
        return product
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@app.put(
    "/products/{product_id}", 
    response_model=ProductResponse,
    tags=["products"],
    summary="آپدیت کامل محصول"
)
async def update_product(
    product_id: int, 
    update_data: ProductUpdate, 
    db: Session = Depends(get_db)
):
    """Update product information"""
    service = ProductService(db)
    product = service.update_product(product_id, update_data)
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    return product

@app.patch(
    "/inventory/{product_id}/stock",
    tags=["inventory"],
    summary="آپدیت موجودی محصول"
)
async def update_inventory_stock(
    product_id: int,
    update_data: InventoryUpdate,
    db: Session = Depends(get_db)
):
    """Update product stock quantity"""
    service = InventoryService(db)
    try:
        inventory = service.update_stock(product_id, update_data)
        if not inventory:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found"
            )
        return {"message": "Stock updated successfully", "new_quantity": inventory.quantity}
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@app.get(
    "/health",
    tags=["system"],
    summary="بررسی سلامت سیستم"
)
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "database": "connected",
        "version": "2.0.0"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)  # تغییر به 127.0.0.1