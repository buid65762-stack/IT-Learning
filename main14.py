# format specifiers = {value:flags} format a value based on What 
#                             flags are inserted
# định dạng hiển thị chữ về quy định về số thập phân
price1 = 3.14159
price2 = -987.65
price3 = 12.34

print(f"Price 1 is ${price1:}")
print(f"Price 2 is ${price2:.3f}")
print(f"Price 3 is ${price3:.3f}")


# While loop = execute some code while some condition remains true

age = int(input("Enter your age: "))

while age < 0:
    print("Age can't be negative")
    age = int(input("Enter your age: "))

print(f"You are {age} years old")



food = input("Enter a food you like (q to quit): ")

while not food == "q":
    print(f"You like {food}")
    food = input("Enter another food you like (q to quit): ")

print("bye")

# dùng để kiểm tra số nguyên hợp lệ từ 1 đến 10
num = int(input("Enter a # between 1 - 10: "))

while num < 1 or num > 10:
    print(f"{num} is not valid")
    num = int(input("Enter a # between 1 - 10: "))

print(f"Your number is {num}")
