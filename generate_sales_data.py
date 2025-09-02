import pandas as pd
import numpy as np
import random
from faker import Faker

# Initialize Faker
fake = Faker()

# Number of records to generate
n = 5000  

# Categories & products
categories = {
    "Electronics": ["Mobile Phone", "Laptop", "Headphones", "Tablet"],
    "Clothing": ["T-Shirt", "Jeans", "Jacket", "Shoes"],
    "Home Appliances": ["Mixer", "Microwave", "Fridge", "Washing Machine"]
}

payment_methods = ["Credit Card", "Cash", "Online", "UPI", "Wallet"]
order_statuses = ["Completed", "Cancelled", "Pending", "Returned"]

data = []

for i in range(1, n+1):
    order_id = f"O{i:05d}"
    order_date = fake.date_between(start_date='-1y', end_date='today')
    delivery_date = order_date + pd.Timedelta(days=random.randint(2, 10))

    cust_id = f"C{random.randint(1000, 9999)}"
    cust_name = fake.name()

    category = random.choice(list(categories.keys()))
    product = random.choice(categories[category])
    product_id = f"P{random.randint(100, 999)}"

    quantity = random.randint(1, 5)
    unit_price = random.randint(200, 2000)
    discount = random.randint(0, 200)
    shipping_cost = random.randint(20, 100)
    total_price = (quantity * unit_price) - discount + shipping_cost

    store_id = f"S{random.randint(10, 99)}"
    store_location = fake.city()

    salesperson_id = f"SP{random.randint(100, 999)}"
    salesperson_name = fake.name()

    order_status = random.choice(order_statuses)
    payment_method = random.choice(payment_methods)
    feedback = random.randint(1, 5)

    country = "India"
    region = fake.state()
    city = fake.city()
    postal_code = fake.postcode()
    currency = "INR"

    cost_of_goods = int(total_price * random.uniform(0.5, 0.8))
    profit = total_price - cost_of_goods

    data.append([
        order_id, order_date, cust_id, cust_name, product_id, category, product,
        quantity, unit_price, total_price, store_id, store_location, payment_method,
        discount, salesperson_id, salesperson_name, shipping_cost, order_status,
        delivery_date, feedback, country, region, city, postal_code, currency,
        cost_of_goods, profit
    ])

# Create DataFrame
columns = [
    "Order ID", "Order Date", "Customer ID", "Customer Name", "Product ID", "Category",
    "Product Name", "Quantity", "Unit Price", "Total Price", "Store ID", "Store Location",
    "Payment Method", "Discount", "Salesperson ID", "Salesperson Name", "Shipping Cost",
    "Order Status", "Delivery Date", "Customer Feedback", "Country", "Region", "City",
    "Postal Code", "Currency", "Cost of Goods", "Profit"
]

df = pd.DataFrame(data, columns=columns)

# Save to CSV
df.to_csv("sales_data.csv", index=False)

print("✅ Sales data generated! Shape:", df.shape)
print(df.head())
# Also save to JSON for Chart.js
df.to_json("sales_data.json", orient="records")
