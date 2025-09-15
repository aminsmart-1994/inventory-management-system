from sqlalchemy.orm import Session
from models.product import Product
from api.schemas import ProductCreate, ProductUpdate

class ProductService:
    def __init__(self, db: Session):
        self.db = db
    
    def get_all_products(self, skip: int = 0, limit: int = 100, category_id: int = None):
        query = self.db.query(Product)
        if category_id:
            query = query.filter(Product.category_id == category_id)
        return query.offset(skip).limit(limit).all()
    
    def get_product(self, product_id: int):
        return self.db.query(Product).filter(Product.id == product_id).first()
    
    def create_product(self, product_data: ProductCreate):
        product = Product(**product_data.dict())
        self.db.add(product)
        self.db.commit()
        self.db.refresh(product)
        return product
    
    def update_product(self, product_id: int, update_data: ProductUpdate):
        product = self.get_product(product_id)
        if product:
            for key, value in update_data.dict().items():
                setattr(product, key, value)
            self.db.commit()
            self.db.refresh(product)
        return product