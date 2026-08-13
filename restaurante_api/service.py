import uuid
from datetime import datetime
from typing import List, Dict, Optional
from .models import MenuItem, OrderCreate, OrderStatus, BillSummary, TableStatus

class RestaurantService:
    def __init__(self):
        self.menu: Dict[int, MenuItem] = {
            1: MenuItem(id=1, name="Ceviche Clasico", category="Entradas", price=8.50, is_available=True),
            2: MenuItem(id=2, name="Lomo a la Plancha", category="Platos Fuertes", price=14.00, is_available=True),
            3: MenuItem(id=3, name="Ensalada Mediterranea", category="Ensaladas", price=6.00, is_available=True),
            4: MenuItem(id=4, name="Jugo Natural", category="Bebidas", price=2.50, is_available=True),
        }
        self.tables: Dict[int, TableStatus] = {i: TableStatus.AVAILABLE for i in range(1, 11)}
        self.orders: Dict[str, dict] = {}
        self.tax_rate = 0.15

    def get_menu(self) -> List[MenuItem]:
        return list(self.menu.values())

    def get_tables(self) -> Dict[int, TableStatus]:
        return self.tables

    def create_order(self, payload: OrderCreate) -> dict:
        if payload.table_number not in self.tables:
            raise ValueError(f"Mesa {payload.table_number} no valida")

        order_id = f"ORD-{uuid.uuid4().hex[:6].upper()}"
        items_detail = []
        subtotal = 0.0

        for item in payload.items:
            if item.menu_item_id not in self.menu:
                raise ValueError(f"Item de menu {item.menu_item_id} no existe")
            dish = self.menu[item.menu_item_id]
            line_cost = dish.price * item.quantity
            subtotal += line_cost
            items_detail.append({
                "item_id": dish.id,
                "name": dish.name,
                "unit_price": dish.price,
                "quantity": item.quantity,
                "total": line_cost
            })

        tax = round(subtotal * self.tax_rate, 2)
        total = round(subtotal + tax, 2)

        order = {
            "order_id": order_id,
            "table_number": payload.table_number,
            "status": OrderStatus.PENDING,
            "items": items_detail,
            "subtotal": round(subtotal, 2),
            "tax": tax,
            "total": total,
            "created_at": datetime.utcnow().isoformat()
        }

        self.orders[order_id] = order
        self.tables[payload.table_number] = TableStatus.OCCUPIED
        return order

    def get_bill(self, order_id: str) -> Optional[BillSummary]:
        order = self.orders.get(order_id)
        if not order:
            return None
        return BillSummary(
            order_id=order["order_id"],
            table_number=order["table_number"],
            subtotal=order["subtotal"],
            tax_amount=order["tax"],
            total=order["total"],
            created_at=datetime.fromisoformat(order["created_at"])
        )

    def update_order_status(self, order_id: str, new_status: OrderStatus) -> Optional[dict]:
        order = self.orders.get(order_id)
        if not order:
            return None
        order["status"] = new_status
        if new_status in [OrderStatus.PAID, OrderStatus.CANCELLED]:
            self.tables[order["table_number"]] = TableStatus.AVAILABLE
        return order

restaurant_service = RestaurantService()
