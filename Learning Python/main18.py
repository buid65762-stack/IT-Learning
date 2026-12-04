# nested loop = A loop within another loop (outer, inner)
#               outer loop:
#                   inner loop:

rows = int(input("Enter the # of rows:"))
columns = int(input("Enter the # of columns:"))
symbol = input("Enter a symbol to use: ")

for x in range(rows):
    for y in range(columns):
        print(symbol, end="")
    print()


# collection = single "variable" used to store multiple values
#   List = [] ordered and changeable. Duplicates OK
#   Set  = {} unordered and immutable, but Add/Remove OK. NO duplicates
#   Tuple = () ordered and unchangeable. Duplicates OK.Faster

fruits = ["apple", "orange", "banana", "coconut"]
# print(dir(fruits))
# print(help(fruits))
# print(len(fruits))
# print("pineapple" in fruits)

# print(fruits.index("apple"))
print(fruits.count("coconut"))
# fruits[0] = "pineapple"
# fruits.append("pineapple")
# fruits.remove("apple")
# fruits.insert(0, "pineapple")
# fruits.sort()
# fruit.reverse()
# fruits.clear()
# print(fruits.index("apple"))
print(fruits.count("pineapple"))

# print(fruits[0])
for fruit in fruits:
    print(fruit)