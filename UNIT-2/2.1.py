# Name        : M Vedant Naidu
# Roll Number : RU-25-10761
# Unit        : 2
# Question    : 2.1 - Modular Retail Inventory & Billing System

import math
from datetime import datetime

import billing_utils

inventory = {
    "P01": {"name": "Rice 5kg", "price": 450.0, "stock": 20, "category": "Grocery"},
    "P02": {"name": "Notebook", "price": 60.0, "stock": 100, "category": "Stationery"},
    "P03": {"name": "Headphones", "price": 1500.0, "stock": 10, "category": "Electronics"},
    "P04": {"name": "T-Shirt", "price": 499.0, "stock": 30, "category": "Clothing"},
    "P05": {"name": "Shampoo", "price": 220.0, "stock": 25, "category": "Personal Care"},
}
promo_categories = {"Electronics", "Clothing"}
cart = []

while True:
    billing_utils.show_inventory(inventory)
    code = input("\nEnter item code (or 'done' to bill): ").strip().upper()
    if code == "DONE":
        break
    qty = input("Enter quantity: ").strip()
    if not qty.isdecimal():
        print("Quantity must be a whole number.")
        continue
    billing_utils.add_to_cart(inventory, cart, code, int(qty))

if not cart:
    print("Cart is empty. No invoice generated.")
else:
    purchased = {inventory[code]["category"] for code, qty in cart}
    now = datetime.now()

    print("\n=================== INVOICE ===================")
    print("Date:", now.strftime("%d-%m-%Y %H:%M:%S"))
    print(f"{'Item':<14}{'Qty':>5}{'Price':>12}{'Amount':>14}")

    subtotal = 0
    for code, qty in cart:
        item = inventory[code]
        amount = item["price"] * qty
        subtotal += amount
        print(f"{item['name']:<14}{qty:>5}{item['price']:>12.2f}{amount:>14.2f}")

    rate = billing_utils.get_discount_rate(subtotal)
    discount = subtotal * rate
    gst = (subtotal - discount) * billing_utils.GST_RATE
    total = subtotal - discount + gst

    print("-" * 47)
    print(f"{'Subtotal':<31}{subtotal:>14.2f}")
    print(f"{f'Discount ({rate:.0%})':<31}{discount:>14.2f}")
    print(f"{f'GST ({billing_utils.GST_RATE:.0%})':<31}{gst:>14.2f}")
    print(f"{'Total payable (rounded up)':<31}{math.ceil(total):>14.2f}")
    print("-" * 47)
    print("Categories purchased     :", ", ".join(sorted(purchased)))
    print("Promotional categories in cart :",
          ", ".join(sorted(purchased & promo_categories)) or "None")
    print("Promotional categories missed  :",
          ", ".join(sorted(promo_categories - purchased)) or "None")