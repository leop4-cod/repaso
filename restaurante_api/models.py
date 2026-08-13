from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, Field
from datetime import datetime

class TableStatus(str, Enum):
    AVAILABLE = "AVAILABLE"
    OCCUPIED = "OCCUPIED"
    RESERVED = "RESERVED"

class OrderStatus(str, Enum):
    PENDING = "PENDING"
    PREPARING = "PREPARING"
    SERVED = "SERVED"
    PAID = "PAID"
    CANCELLED = "CANCELLED"

class MenuItem(BaseModel):
    id: int
    name: str
    category: str
    price: float
    is_available: bool = True

class OrderItem(BaseModel):
    menu_item_id: int
    quantity: int = Field(gt=0)
    notes: Optional[str] = None

class OrderCreate(BaseModel):
    table_number: int
    items: List[OrderItem]

class BillSummary(BaseModel):
    order_id: str
    table_number: int
    subtotal: float
    tax_amount: float
    total: float
    created_at: datetime
