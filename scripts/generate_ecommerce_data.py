import json
import random
from datetime import datetime, timedelta
from pathlib import Path


def rand_date(start: datetime, days: int = 365) -> str:
    return (
        start
        + timedelta(
            days=random.randint(0, days),
            hours=random.randint(0, 23),
            minutes=random.randint(0, 59),
        )
    ).strftime("%Y-%m-%d %H:%M:%S")


def build_dataset() -> dict:
    random.seed(42)

    num_users = 40
    num_products = 35
    num_orders = 45

    base_date = datetime(2024, 1, 1)

    first_names = [
        "Alex",
        "Jamie",
        "Taylor",
        "Jordan",
        "Casey",
        "Morgan",
        "Riley",
        "Drew",
        "Skyler",
        "Avery",
        "Parker",
        "Harper",
        "Rowan",
        "Logan",
        "Quinn",
        "Reese",
        "Shawn",
        "Hayden",
        "Elliot",
        "Kendall",
    ]
    last_names = [
        "Lee",
        "Patel",
        "Nguyen",
        "Garcia",
        "Martinez",
        "Walker",
        "Anderson",
        "Kim",
        "Hughes",
        "Ramirez",
        "Griffin",
        "Diaz",
        "Murphy",
        "Foster",
        "Jennings",
        "Reynolds",
        "Hansen",
        "Cooper",
        "Jenkins",
        "Ellis",
    ]

    def unique_email(name: str, idx: int) -> str:
        base = name.lower().replace(" ", ".")
        domains = ["example.com", "shopper.io", "mail.net"]
        return f"{base}{idx}@{random.choice(domains)}"

    users = []
    for i in range(1, num_users + 1):
        name = f"{random.choice(first_names)} {random.choice(last_names)}"
        users.append(
            {
                "id": i,
                "name": name,
                "email": unique_email(name, i),
                "created_at": rand_date(base_date),
            }
        )

    categories = [
        "Electronics",
        "Home",
        "Outdoors",
        "Beauty",
        "Toys",
        "Books",
        "Clothing",
        "Grocery",
    ]

    products = []
    for i in range(1, num_products + 1):
        prod_name = f"Product {i:02d}"
        products.append(
            {
                "id": i,
                "name": prod_name,
                "category": random.choice(categories),
                "price": round(random.uniform(5, 500), 2),
            }
        )

    statuses = ["pending", "processing", "shipped", "delivered", "cancelled"]

    orders = []
    for i in range(1, num_orders + 1):
        order = {
            "id": i,
            "user_id": random.randint(1, num_users),
            "order_date": rand_date(base_date, 300),
            "status": random.choices(statuses, weights=[2, 3, 4, 5, 1])[0],
        }
        orders.append(order)

    order_items = []
    item_id = 1
    for order in orders:
        for _ in range(random.randint(1, 4)):
            product = random.choice(products)
            quantity = random.randint(1, 3)
            order_items.append(
                {
                    "id": item_id,
                    "order_id": order["id"],
                    "product_id": product["id"],
                    "quantity": quantity,
                    "price": round(product["price"] * quantity, 2),
                }
            )
            item_id += 1

    payment_methods = ["card", "paypal", "bank_transfer", "gift_card"]
    payment_statuses = ["authorized", "captured", "failed", "refunded"]

    payments = []
    for order in orders:
        amount = round(
            sum(item["price"] for item in order_items if item["order_id"] == order["id"]),
            2,
        )
        if amount == 0:
            continue
        payments.append(
            {
                "id": len(payments) + 1,
                "order_id": order["id"],
                "amount": amount,
                "method": random.choice(payment_methods),
                "payment_date": rand_date(base_date, 320),
                "status": random.choices(payment_statuses, weights=[4, 5, 1, 1])[0],
            }
        )

    return {
        "users": users,
        "products": products,
        "orders": orders,
        "order_items": order_items,
        "payments": payments,
    }


def main() -> None:
    dataset = build_dataset()
    output_path = Path("data") / "synthetic_ecommerce.json"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(dataset, indent=2), encoding="utf-8")
    print(f"Generated {output_path} with dataset summary:")
    for key, value in dataset.items():
        print(f"- {key}: {len(value)} rows")


if __name__ == "__main__":
    main()

