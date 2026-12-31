import json, os

with open("data/shop.json") as f:
    SHOP = json.load(f)

def get_order(order_id):
    for o in SHOP["orders"]:
        if o["id"] == order_id:
            cust = [c for c in SHOP["customers"] if c["id"] == o["customer_id"]][0]
            return {**o, "customer": cust}
    return None

def refund(order_id, amount):
    return f"Refund done: order {order_id}, amount Rs {amount}"

def send_email(to, message):
    with open("data/email_log.txt", "a") as f:
        f.write(f"TO: {to} | {message}\n")
    return f"Email sent to {to}"

def read_file(path):
    with open(path) as f:
        return f.read()

def search_products(name):
    return [p for p in SHOP["products"] if name.lower() in p["name"].lower()]
