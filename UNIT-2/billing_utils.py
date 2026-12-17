# Name        : M Vedant Naidu
# Roll Number : RU-25-10761
# Unit        : 2
# Question    : 2.1 - Modular Retail Inventory & Billing System (helper module)

GST_RATE = 0.18


def show_inventory(inventory):
    print(f"\n{'Code':<6}{'Name':<12}{'Category':<13}{'Price':>9}{'Stock':>7}")
    for code, item in inventory.items():
        print(f"{code:<6}{item['name']:<12}{item['category']:<13}"
              f"{item['price']:>9.2f}{item['stock']:>7}")


def add_to_cart(inventory, cart, code, qty):
    """Add an item to the cart list and reduce the stock."""
    if code not in inventory:
        print("Invalid item code.")
    elif qty <= 0 or qty > inventory[code]["stock"]:
        print("Invalid quantity or not enough stock.")
    else:
        inventory[code]["stock"] -= qty
        cart.append((code, qty))
        print("Added to cart.")


def get_discount_rate(subtotal):
    """Tiered discount based on the bill amount."""
    if subtotal >= 5000:
        return 0.15
    elif subtotal >= 2000:
        return 0.10
    elif subtotal >= 1000:
        return 0.05
    return 0.0