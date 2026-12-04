# hàm tính toán cơ bản ko cần import và thư viện math
x = 3.14    
y = 4
z = 5

# result = round(x)
# result = abs(y)
# result = pow(4, 3)
# result = max(x, y, z)
result = min(x, y, z)

print(result)

# đây là phần mô đun, minh họa cách dùng các hằng số và hàm toán học nâng cao sau khi thêm thư viện math
import math

x = 9.9

# print(math.pi)
# print(math.e)
# result = math.sqrt(x)
# result = math.ceil(x)
result = math.floor(x)

print(result)

# Hàm tính cạnh huyền c trong tam giác vuông bằng đinh lý pytago
import math 

a = float(input("Enter side A: "))
b = float(input("Enter side B: "))

c = math.sqrt(pow(a, 2) + pow(b, 2))

print(f"Side C = {c}")