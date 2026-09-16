# Truthy & Falsy values
# Falsy - False, None, 0, 0.0, empty string, empty list, empty dict, empty set, empty tuple
print(bool(False))
print(bool(None))
print(bool(0))
print(bool(0.0))
print(bool(""))
print(bool([]))
print(bool({}))
print(bool(set()))
print(bool(()))

# Everything else is Truthy
print(bool(1))
print(bool(-5))
print(bool("0"))
print(bool(" "))
print(bool([0]))
print(bool({"a": 1}))

items = []
if items:
    print("list has items")
else:
    print("list is empty")

user_name = "srivatsan"
if user_name:
    print(f"Hello {user_name}")
