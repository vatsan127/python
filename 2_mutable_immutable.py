# Mutable & Immutable Types
# Immutable - NUMBERS, STRINGS, BOOLEAN & TUPLES
x = 1
print(id(x))

x = x + 1
print(id(x))

greeting = "hello"
print(id(greeting))
greeting = greeting + " world"
print(id(greeting))

flag = True
print(id(flag))
flag = not flag
print(id(flag))

point = (1, 2)
print(id(point))
point = point + (3,)
print(id(point))

# Mutable - LISTS, DICTS & SETS
numbers = [1, 2, 3]
print(id(numbers))
numbers.append(4)
print(id(numbers))

marks = {"maths": 90}
print(id(marks))
marks["science"] = 85
print(id(marks))

colours = {"red", "blue"}
print(id(colours))
colours.add("green")
print(id(colours))
