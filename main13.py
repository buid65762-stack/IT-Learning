# đây là dùng để đo độ dài chuỗi, tìm vị trí ký tự, đổi kiểu chữ hoa/thường và kiểm tra loại ký tự bên trong chuỗi
name = input("Enter your full name: ")

length = len(name)
first_o = name.find("o")
last_q = name.rfind("q")
cap_name = name.capitalize()
upper_name = name.upper()
lower_name = name.lower()
is_digit = name.isdigit()
is_alpha = name.isalpha()

print(f"Length: {length}")
print(f"First 'o' index: {first_o}")
print(f"Last 'q' index: {last_q}")
print(f"Capitalize: {cap_name}")
print(f"Upper: {upper_name}")
print(f"Lower: {lower_name}")
print(f"Is digit: {is_digit}")
print(f"Is alpha: {is_alpha}")



# Validate user input exercise
# 1. username is no more than 12 characters
# 2. username must not contain spaces
# 3. username must not contain digits

username = input("Enter a username: ")

if len(username) > 12:   #Nếu vượt quá 12 ký tự thì sẽ báo lỗi và dừng các điều kiện sau
    print("Your username can't be more than 12 characters")
elif not username.find(" ") == -1: #trả về -1 nếu không có dấu cách. Do đó username.find == -1 là True khi không có dấu cách; thêm not nghĩa là có chứa dấu cách thì báo lỗi.
    print("Your username can't contain spaces")
elif not username.isalpha():
    print("Your username can't contain numbers")
else:
    print(f"Welcome {username}")