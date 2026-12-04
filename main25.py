# funcion = A block of reusable code
#           place () after the function name to invoke it
def happy_birthday(name, age):
    print(f"Happy birthday to {name}!")
    print(f"You are {age} years old!")
    print("Happy birthday to you!")
    print()


happy_birthday("Bro", 20)
happy_birthday("Steve", 30)
happy_birthday("Joe", 40)

# dùng câu lệnh return trong hàm python để trả về kết quả về cho nơi gọi hàm
def create_name(first, last):
    first = first.capitalize()
    last = last.capitalize()
    return first + " " + last


full_name = create_name("spongebob", "squarepants")
print(full_name)

# keyword arguments = an argument preceded by an identifier
#                     helps with readability
#                     order of arguments doesn't matter
#                     1. positional 2. default 3.KEYWORD 4. arbitrary

def get_phone(country, area, first, last):
    return f"{country}"