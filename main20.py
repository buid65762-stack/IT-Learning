
num_pad = ((1, 2, 3),
           (4, 5, 6),
           (7, 8, 9),
           ("*", 0, "#"))

for row in num_pad:
    for num in row:
        print(num, end=" ")
    print()

# dictionary = a collection of {key:value} pairs
#              ordered and chageable. No duplicates

capitals = {"USA": "Washington D.C.",
            "India": "New Delhi",
            "China": "Beijing",
            "Russia": "Moscow"}
# print(dir(capitals))
# print(help(capitals))
print(capitals.get("Japan"))

# if capitals.get("Russia"):
#    print("That capital exists")
# else:
#    print("That capital doesn't exist")

# capitals.update({"Germany": "Berlin"})
# capitals.update({"USA": "Detroit"})
# capitals.pop("China")
# capitals.popiteam()
# capitals.clears

# keys = capitals.keys()
# for key in capitals.keys():
# print(key)

# values = capitals.values()
# for value in capitals.values():
# print(value)

# items = capitals.items()
for key, value in capitals.items():
    print(f"{key}: {value}")
