from contextlib import asynccontextmanager
from datetime import datetime, timezone
import logging

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from kafka.errors import KafkaError

from api.kafka_producer import (
    create_producer,
    publish_order
)


logger = logging.getLogger(__name__)
orders = {}


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.producer = create_producer()
    print("Kafka Producer initialized", flush=True)

    try:
        yield
    finally:
        app.state.producer.close()
        print("Kafka Producer closed", flush=True)


app = FastAPI(
    title="Real-Time E-Commerce Analytics API",
    description="Real-time e-commerce order ingestion",
    version="1.1.0",
    lifespan=lifespan
)


class Order(BaseModel):
    order_id: str = Field(min_length=1)
    customer_id: str = Field(min_length=1)
    product_id: str = Field(min_length=1)
    product_name: str = Field(min_length=1)
    category: str
    quantity: int = Field(gt=0)
    price: float = Field(gt=0, allow_inf_nan=False)


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "ecommerce-api"
    }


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

    try:
        kafka_metadata = publish_order(
            app.state.producer,
            order_data
        )

    except KafkaError as e:
        logger.exception("Kafka publication failed")

        raise HTTPException(
            status_code=503,
            detail="Kafka publication failed"
        ) from e

    orders[order.order_id] = order_data

    return {
        "message": "Order created successfully",
        "order": order_data,
        "kafka": kafka_metadata
    }


@app.get("/orders/{order_id}")
def get_order(order_id: str):

    if order_id not in orders:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    return orders[order_id]
