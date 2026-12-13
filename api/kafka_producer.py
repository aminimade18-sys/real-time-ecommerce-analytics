import json
import os

from kafka import KafkaProducer


KAFKA_BOOTSTRAP_SERVERS = os.getenv(
    "KAFKA_BOOTSTRAP_SERVERS",
    "127.0.0.1:29092"
)

KAFKA_TOPIC = "orders"


def create_producer():
    return KafkaProducer(
        bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
        acks="all",
        retries=3,
        enable_idempotence=True,
        max_block_ms=10000,
        request_timeout_ms=10000
    )


def publish_order(producer, order):
    future = producer.send(
        KAFKA_TOPIC,
        key=order["order_id"].encode("utf-8"),
        value=json.dumps(order).encode("utf-8")
    )

    metadata = future.get(timeout=15)

    return {
        "topic": metadata.topic,
        "partition": metadata.partition,
        "offset": metadata.offset
    }
