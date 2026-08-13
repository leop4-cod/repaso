from fastapi import FastAPI, HTTPException
from .models import OrderCreate, OrderStatus
from .service import restaurant_service

app = FastAPI(
    title="Restaurant Management API",
    description="REST API for table management, kitchen orders, and automated bill calculation",
    version="1.0.0"
)

@app.get("/health")
def healthcheck():
    return {"status": "UP", "service": "restaurant-api"}

@app.get("/api/tables")
def list_tables():
    return {"tables": restaurant_service.get_tables()}

@app.get("/api/menu")
def get_menu():
    return {"menu": restaurant_service.get_menu()}

@app.post("/api/orders", status_code=201)
def create_order(payload: OrderCreate):
    try:
        order = restaurant_service.create_order(payload)
        return {"success": True, "data": order}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/api/orders/{order_id}/bill")
def get_order_bill(order_id: str):
    bill = restaurant_service.get_bill(order_id)
    if not bill:
        raise HTTPException(status_code=404, detail="Orden no encontrada")
    return {"success": True, "data": bill}

@app.patch("/api/orders/{order_id}/status")
def update_status(order_id: str, status: OrderStatus):
    updated = restaurant_service.update_order_status(order_id, status)
    if not updated:
        raise HTTPException(status_code=404, detail="Orden no encontrada")
    return {"success": True, "data": updated}
