import random
import time
import uuid
import requests
from faker import Faker


fake = Faker()

API_URL = "http://127.0.0.1:8000/orders"

PRODUCTS = [
    ("P001", "Laptop", "Electronics", 7500),
    ("P002", "Smartphone", "Electronics", 3500),
    ("P003", "Headphones", "Electronics", 450),
    ("P004", "T-shirt", "Fashion", 150),
    ("P005", "Sneakers", "Fashion", 650),
    ("P006", "Coffee Machine", "Home", 1200),
    ("P007", "Office Chair", "Furniture", 1500),
    ("P008", "Backpack", "Accessories", 300)
]


def generate_order():

    product = random.choice(PRODUCTS)

    return {
        "order_id": str(uuid.uuid4()),
        "customer_id": f"CUST{fake.random_int(min=1, max=1000):04d}",
        "product_id": product[0],
        "product_name": product[1],
        "category": product[2],
        "quantity": random.randint(1, 5),
        "price": product[3]
    }


def send_order(order):

    try:
        response = requests.post(
            API_URL,
            json=order,
            timeout=5
        )

        if response.status_code == 201:

            data = response.json()["order"]

            print(
                f"[SUCCESS] "
                f"{data['product_name']} | "
                f"Quantity: {data['quantity']} | "
                f"Total: {data['total_amount']} MAD"
            )

        else:
            print(
                f"[ERROR] {response.status_code} "
                f"{response.text}"
            )

    except requests.exceptions.RequestException as e:
        print(f"[CONNECTION ERROR] {e}")


def main():

    print("E-Commerce Order Generator Started")

    try:
        while True:

            order = generate_order()

            send_order(order)

            time.sleep(1)

    except KeyboardInterrupt:
        print("\nOrder Generator Stopped")


if __name__ == "__main__":
    main()
