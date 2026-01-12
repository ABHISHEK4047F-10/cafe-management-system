import qrcode


# Menu & Prices
MENU_CARD = {
    "Pizza": 50,
    "Pasta": 60,
    "Coffee": 50,
    "Burger": 79,
    "Salad": 20,
    "Noodles": 42,
    "Tea": 10,
    "Chips": 20,
    "Momos": 80,
    "French_Fries": 69
}

# Greeting
print("🍽️ Welcome to Ranjit Restaurant 🍽️\n")
for item, price in MENU_CARD.items():
    print(f"{item}: Rs {price}")

order_total = 0

# First order
item_1 = input("\nEnter item name you want to order: ").title()
if item_1 in MENU_CARD:
    order_total += MENU_CARD[item_1]
    print(f"✅ {item_1} added to order")
else:
    print("❌ Item not available")

# Second order
another_order = input("Do you want to add another item? (yes/no): ").lower()
if another_order == "yes":
    item_2 = input("Enter second item name: ").title()
    if item_2 in MENU_CARD:
        order_total += MENU_CARD[item_2]
        print(f"✅ {item_2} added to order")
    else:
        print("❌ Item not available")

print(f"\n💰 Total Amount to Pay: Rs {order_total}")
print (f"Thank You Visting Ranjit Restorent & saty helthy & Safe ...jay hind.. ")

# ---------------- PAYMENT QR CODE ---------------- #

upi_id = "BHARATPE9S0Q7G2C9R709463@yesbankltd"        # 🔴 Replace with real UPI ID
payee_name = "RanjitRestaurant"

upi_link = f"upi://pay?pa={upi_id}&pn={payee_name}&am={order_total}&cu=INR"

qr = qrcode.make(upi_link)
qr.save("payment_qr.png")

print("\n📱 Scan the QR Code to Pay")
print("✅ QR Code saved as payment_qr.png")