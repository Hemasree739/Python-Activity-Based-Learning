
# Case Study 9: Tuple-Based Product Catalogue Audit

# Store product details using tuples
products = (
    (101, "Laptop", 55000, 5),
    (102, "Mouse", 500, 0),
    (103, "Keyboard", 1200, 10),
    (104, "Monitor", 12000, 3),
    (105, "Headphones", 2000, 0)
)

# Display product catalogue
print("PRODUCT CATALOGUE")
print("-----------------------------")

for product in products:
    product_id, name, price, quantity = product

    print("Product ID:", product_id)
    print("Product Name:", name)
    print("Price:", price)
    print("Quantity:", quantity)
    print("-----------------------------")

# Calculate total inventory value
total_value = 0

for product in products:
    price = product[2]
    quantity = product[3]

    total_value += price * quantity

print("\nTotal Inventory Value:", total_value)

# Identify out-of-stock products
print("\nOUT OF STOCK PRODUCTS")

found = False

for product in products:
    if product[3] == 0:
        print(product[1])
        found = True

if not found:
    print("No products are out of stock.")

# Find the most expensive product
most_expensive = products[0]

for product in products:
    if product[2] > most_expensive[2]:
        most_expensive = product

print("\nMOST EXPENSIVE PRODUCT")
print("Name:", most_expensive[1])
print("Price:", most_expensive[2])
