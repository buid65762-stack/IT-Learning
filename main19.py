# Shopping cart program

foods = []
prices = []
total = 0

while True:
    food = input("Enter a food to buy (q to quit): ")
    if food == "q":
        break
    else:
        price = float(input(f"Enter the price of a {food}: $"))
        foods.append(food)
        prices.append(price)

print("_ _ _ _ _ YOUR CART _ _ _ _ _")

for food in foods:
    print(foods, end =" ")

for price in prices:
    total += price

print(f"Your total is: ${total}")