from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(
    title="Usecase1 Order API",
    description="E-commerce order management API",
    version="1.0.0",
)


# Request data validation
class OrderCreate(BaseModel):
    product_name: str = Field(min_length=2)
    quantity: int = Field(gt=0)
    unit_price: float = Field(gt=0)


# In-memory order storage for this demonstration
orders = {}
order_counter = 1


@app.get("/")
def home():
    return {"message": "Welcome to Usecase1 Order API", "version": "1.0.0"}


@app.get("/health")
def health_check():
    return {"status": "healthy", "application": "usecase1-api"}


@app.post("/orders", status_code=201)
def create_order(order: OrderCreate):
    global order_counter

    new_order = {
        "order_id": order_counter,
        "product_name": order.product_name,
        "quantity": order.quantity,
        "unit_price": order.unit_price,
        "total_price": order.quantity * order.unit_price,
    }

    orders[order_counter] = new_order
    order_counter += 1

    return new_order


@app.get("/orders/{order_id}")
def get_order(order_id: int):
    if order_id not in orders:
        raise HTTPException(status_code=404, detail="Order not found")

    return orders[order_id]
