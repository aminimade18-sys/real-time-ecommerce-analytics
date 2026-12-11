from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from datetime import datetime, timezone


app = FastAPI(
    title="Real-Time E-Commerce Analytics API",
    description="Real-time e-commerce order ingestion",
    version="1.0.0"
)


# Data model
class Order(BaseModel):
    order_id: str = Field(min_length=1)
    customer_id: str = Field(min_length=1)
    product_id: str = Field(min_length=1)
    product_name: str = Field(min_length=1)
    category: str
    quantity: int = Field(gt=0)
    price: float = Field(gt=0)


# Temporary in-memory storage
orders = {}


# Health check
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "ecommerce-api"
    }


# Create an order
@app.post("/orders", status_code=201)
def create_order(order: Order):

    if order.order_id in orders:
        raise HTTPException(
            status_code=409,
            detail="Order already exists"
        )

    order_data = order.model_dump()

    order_data["total_amount"] = round(
        order.quantity * order.price, 2
    )

    order_data["timestamp"] = datetime.now(
        timezone.utc
    ).isoformat()

    orders[order.order_id] = order_data

    return {
        "message": "Order created successfully",
        "order": order_data
    }


# Retrieve an order
@app.get("/orders/{order_id}")
def get_order(order_id: str):

    if order_id not in orders:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    return orders[order_id]
