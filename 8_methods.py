# Methods
def greet():
    print("Good Morning")

greet()


# Positional arguments
def add(a, b):
    return a + b

print(add(2, 3))


# Keyword arguments
def student(name, mark, grade):
    print(f"{name} scored {mark} and got grade {grade}")

student("srivatsan", 90, "A")
student(name="srivatsan", mark=90, grade="A")
student(mark=90, grade="A", name="srivatsan")
student("srivatsan", grade="A", mark=90)


# Default values
def power(base, exponent=2):
    return base ** exponent

print(power(5))
print(power(5, 3))
print(power(5, exponent=3))


# *args - any number of positional arguments
def total(*numbers):
    print(numbers)
    return sum(numbers)

print(total(1, 2, 3))
print(total(1, 2, 3, 4, 5))


# **kwargs - any number of keyword arguments
def profile(**details):
    print(details)
    for key, value in details.items():
        print(f"{key} = {value}")

profile(name="srivatsan", age=25, city="chennai")


# Returning multiple values
def min_max(numbers):
    return min(numbers), max(numbers)

low, high = min_max([4, 1, 9, 7])
print(low, high)


# Scope
# Local - exists only inside the method
def show_local():
    message = "inside"
    print(message)

show_local()
# print(message) -> NameError, message does not exist out here


# Global - readable inside the method
app_name = "agentic"

def read_global():
    print(app_name)

read_global()


# Assigning inside makes it a new local, the global is untouched
def shadow_global():
    app_name = "local copy"
    print(app_name)

shadow_global()
print(app_name)


# global keyword - rebinds the global itself
def change_global():
    global app_name
    app_name = "changed"

change_global()
print(app_name)


# nonlocal - rebinds the enclosing method's variable
def outer():
    count = 0

    def inner():
        nonlocal count
        count = count + 1

    inner()
    inner()
    print(count)

outer()


# A mutable global can be changed without the global keyword
scores = []

def add_score(mark):
    scores.append(mark)

add_score(90)
add_score(85)
print(scores)


# if and for blocks do not create a scope
if True:
    inside_if = "still visible"

for i in range(3):
    pass

print(inside_if)
print(i)
