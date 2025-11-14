import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

random.seed(42)

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)


def random_date(start: datetime, end: datetime) -> datetime:
    delta = end - start
    return start + timedelta(seconds=random.randint(0, int(delta.total_seconds())))


def write_csv(path: Path, headers, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)


today = datetime(2025, 11, 14)
signup_start = datetime(2022, 1, 1)
order_start = datetime(2023, 1, 1)

first_names = [
    "Aarav",
    "Vihaan",
    "Saanvi",
    "Ishita",
    "Rohan",
    "Meera",
    "Ananya",
    "Kabir",
    "Advait",
    "Tara",
    "Neha",
    "Vikram",
    "Divya",
    "Priya",
    "Krish",
    "Riya",
    "Siddharth",
    "Kavya",
    "Nikhil",
    "Sara",
]

last_names = [
    "Sharma",
    "Patel",
    "Verma",
    "Gupta",
    "Iyer",
    "Mehta",
    "Nair",
    "Kapoor",
    "Bhat",
    "Kulkarni",
    "Banerjee",
    "Chawla",
    "Desai",
    "Sethi",
    "Ghosh",
    "Joshi",
    "Menon",
    "Khanna",
    "Reddy",
    "Malhotra",
]

email_domains = ["example.com", "shopmail.com", "retailhub.io", "buyers.net"]

categories = {
    "Electronics": [
        "Noise-Cancelling Headphones",
        "Smartphone",
        "Bluetooth Speaker",
        "Action Camera",
        "Fitness Tracker",
        "Wireless Charger",
        "4K Monitor",
    ],
    "Home & Kitchen": [
        "Air Fryer",
        "Espresso Machine",
        "Robot Vacuum",
        "Ceramic Cookware Set",
        "Smart LED Bulb Pack",
        "Standing Mixer",
        "Water Purifier",
    ],
    "Fashion": [
        "Organic Cotton T-Shirt",
        "Athleisure Joggers",
        "Leather Tote Bag",
        "Denim Jacket",
        "Performance Sneakers",
        "Minimalist Watch",
        "Wool Scarf",
    ],
    "Beauty": [
        "Vitamin C Serum",
        "Hydrating Face Cream",
        "Matte Lipstick Kit",
        "Soothing Sheet Masks",
        "Repair Hair Oil",
        "Mineral Sunscreen",
        "Aloe Body Lotion",
    ],
    "Sports & Outdoors": [
        "Camping Tent",
        "Hiking Backpack",
        "Insulated Water Bottle",
        "Foam Yoga Mat",
        "Adjustable Dumbbells",
        "Cycling Helmet",
        "Trail Running Shoes",
    ],
    "Books & Media": [
        "Productivity Planner",
        "Historical Fiction Novel",
        "Cookbook",
        "Personal Finance Guide",
        "Children's Story Collection",
        "Photography Tutorial",
        "Mindfulness Journal",
    ],
}

payment_methods = ["card", "upi", "netbanking", "wallet", "cod"]
order_statuses = ["processing", "shipped", "delivered", "cancelled"]

customers = []
customer_count = 80
for cid in range(1, customer_count + 1):
    first = random.choice(first_names)
    last = random.choice(last_names)
    name = f"{first} {last}"
    handle = f"{first.lower()}.{last.lower()}{random.randint(10, 99)}"
    email = f"{handle}@{random.choice(email_domains)}"
    signup_date = random_date(signup_start, today).date().isoformat()
    customers.append(
        {
            "customer_id": cid,
            "name": name,
            "email": email,
            "signup_date": signup_date,
        }
    )

products = []
product_prices = {}
product_id = 1
target_products = 60
all_categories = list(categories.items())
while len(products) < target_products:
    category, items = random.choice(all_categories)
    name = random.choice(items)
    price = round(random.uniform(9.99, 499.99), 2)
    products.append(
        {
            "product_id": product_id,
            "name": name,
            "category": category,
            "price": f"{price:.2f}",
        }
    )
    product_prices[product_id] = price
    product_id += 1

orders = []
order_count = 70
for oid in range(1, order_count + 1):
    customer_id = random.randint(1, customer_count)
    order_date = random_date(order_start, today).date().isoformat()
    status = random.choices(order_statuses, weights=[5, 4, 8, 1])[0]
    orders.append(
        {
            "order_id": oid,
            "customer_id": customer_id,
            "order_date": order_date,
            "status": status,
        }
    )

order_items = []
order_totals = {order["order_id"]: 0.0 for order in orders}
order_item_id = 1

def add_item(order_id: int):
    global order_item_id
    product_id_choice = random.randint(1, target_products)
    quantity = random.randint(1, 4)
    line_total = product_prices[product_id_choice] * quantity
    order_totals[order_id] += line_total
    order_items.append(
        {
            "order_item_id": order_item_id,
            "order_id": order_id,
            "product_id": product_id_choice,
            "quantity": quantity,
        }
    )
    order_item_id += 1


for order in orders:
    add_item(order["order_id"])

desired_items = 90
extra_items = max(0, desired_items - len(order_items))
for _ in range(extra_items):
    add_item(random.randint(1, order_count))

payments = []
for order in orders:
    order_id = order["order_id"]
    amount = round(order_totals[order_id], 2)
    if amount == 0:
        amount = round(random.uniform(20.0, 150.0), 2)
    payment_date = datetime.fromisoformat(order["order_date"]) + timedelta(
        days=random.randint(0, 3)
    )
    if payment_date > today:
        payment_date = today
    payments.append(
        {
            "payment_id": len(payments) + 1,
            "order_id": order_id,
            "amount": f"{amount:.2f}",
            "method": random.choice(payment_methods),
            "payment_date": payment_date.date().isoformat(),
        }
    )

write_csv(
    DATA_DIR / "customers.csv",
    ["customer_id", "name", "email", "signup_date"],
    customers,
)
write_csv(
    DATA_DIR / "products.csv",
    ["product_id", "name", "category", "price"],
    products,
)
write_csv(
    DATA_DIR / "orders.csv",
    ["order_id", "customer_id", "order_date", "status"],
    orders,
)
write_csv(
    DATA_DIR / "order_items.csv",
    ["order_item_id", "order_id", "product_id", "quantity"],
    order_items,
)
write_csv(
    DATA_DIR / "payments.csv",
    ["payment_id", "order_id", "amount", "method", "payment_date"],
    payments,
)

print(f"Generated datasets in {DATA_DIR.resolve()}")

