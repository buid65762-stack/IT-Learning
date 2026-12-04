# for loops = execute a block of code a fixed number of times.
#             You can interate over a range, string , sequence, etc.

credit_card = "1234-5678-9012-3456"

for x in credit_card:
    print(x)

for x in range(1, 21):
    if x == 13:
        continue
    else:
        print(x)

for x in range(1, 21):
    if x == 13:
        break
    else:
        print(x)
# dùng vòng lặp for để duyệt qua chuỗi và dãy số kết hợp continue và break