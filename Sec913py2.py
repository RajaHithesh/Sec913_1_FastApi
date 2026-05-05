products = [
    {"name": "Laptop", "price": 999.99},
    {"name": "phone", "price": 499.99},
    {"name": "Headphones", "price": 199.99},
    {"name": "Tablet", "price": 299.99}
]

#define range
min_price = int(input("Enter minimum price: "))
max_price = int(input("Enter maximum price: "))

#filter products 
filtered_products = [p for p in products if min_price <= p["price"] <= max_price]

#sort by price
sorted_products = sorted(filtered_products, key=lambda x: x["price"])

#display results
for p in sorted_products:
    print(p["name"], "-", p["price"])