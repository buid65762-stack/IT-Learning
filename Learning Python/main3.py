# input() = A function that  prompts the user to enter data
#         Returns the  enterted data as a string

name = input("What is your name?: ")
age = input("How old are you?: ")

age = int(age)
age = age + 1

print(f"Hello {name}!")
print(f"HAPPY BIRTHDAY!")
print(f"You are {age} years old")