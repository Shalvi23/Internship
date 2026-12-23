#2. Product Inventory 
#• Create a dictionary containing product names and quantities. 
#• Allow the user to purchase products. 
#• Reduce the available quantity. 
#• Display products that are out of stock.

products = {
    "apple": 50,
    "banana": 30,
    "orange": 20
}
def purchase_product(product_name, quantity):
    if product_name in products:
        if products[product_name] >= quantity:
            products[product_name] -= quantity
            print(f"Purchased {quantity} {product_name}(s).")
        else:
            print(f"Not enough {product_name} in stock.")
    else:
        print(f"{product_name} is not available.")

while True:
    print("\nAvailable Products:")
    for product, quantity in products.items():
        print(f"{product}: {quantity}")

    product_name = input("Enter the product name to purchase (or 'exit' to quit): ")
    if product_name.lower() == 'exit':
        break

    quantity = int(input(f"Enter the quantity of {product_name} to purchase: "))
    purchase_product(product_name, quantity)

print("\nProducts that are out of stock:")
for product, quantity in products.items():
    if quantity == 0:
        print(product)


