from sqlalchemy.orm import Session
from models.inventory import Inventory
from api.schemas import InventoryUpdate

class InventoryService:
    def __init__(self, db: Session):
        self.db = db
    
    def update_stock(self, product_id: int, update_data: InventoryUpdate):
        inventory = self.db.query(Inventory).filter(Inventory.product_id == product_id).first()
        
        if not inventory:
            # Create new inventory record if it doesn't exist
            inventory = Inventory(product_id=product_id, quantity=update_data.quantity)
            self.db.add(inventory)
        else:
            inventory.quantity = update_data.quantity
        
        self.db.commit()
        self.db.refresh(inventory)
        return inventory