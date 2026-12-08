shopping_cart = [
    ["Apple", 100, 2],
    ["Banana", 50, 3],
    ["Mango", 150, 2]
]
name, price, quantity = shopping_cart[0]
name1, price1, quantity1 = shopping_cart[1]
name2, price2, quantity2 = shopping_cart[2]
print(f"The Total cost of {name} is: {price * quantity}")
print(f"The Total cost of {name1} is: {price1 * quantity1}")
print(f"The Total cost of {name2} is: {price2 * quantity2}")

print(f"The Total cost of all items is: {(price * quantity) + (price1 * quantity1) + (price2 * quantity2)}")