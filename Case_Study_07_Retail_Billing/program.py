
print("===== RETAIL BILLING SYSTEM =====")

n = int(input("Enter number of products: "))

products = []
subtotal = 0
total_tax = 0

for i in range(n):
    print("\nProduct", i + 1)

    name = input("Enter product name: ")
    category = input("Enter category (Food/Clothing/Electronics): ").lower()
    price = float(input("Enter price: "))
    quantity = int(input("Enter quantity: "))

    amount = price * quantity

    if category == "food":
        tax_rate = 5
    elif category == "clothing":
        tax_rate = 12
    elif category == "electronics":
        tax_rate = 18
    else:
        print("Invalid category!")
        tax_rate = 0

    tax = amount * tax_rate / 100

    subtotal += amount
    total_tax += tax

    products.append([name, quantity, amount, tax])

# Discount calculation
if subtotal >= 5000:
    discount_rate = 10
elif subtotal >= 1000:
    discount_rate = 5
else:
    discount_rate = 0

discount = subtotal * discount_rate / 100

# Maximum discount limit
if discount > 1000:
    discount = 1000

final_amount = subtotal - discount + total_tax

# Display invoice
print("\n========== CUSTOMER INVOICE ==========")

print("Product\t\tQty\tAmount\tTax")

for product in products:
    print(product[0], "\t", product[1],
          "\t", product[2], "\t", round(product[3], 2))

print("--------------------------------------")
print("Subtotal: ₹", round(subtotal, 2))
print("Discount: ₹", round(discount, 2))
print("Total Tax: ₹", round(total_tax, 2))
print("Final Amount: ₹", round(final_amount, 2))

print("======================================")
