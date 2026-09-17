print("Hello World")


def merge_name(first_name, last_name=''):
    return f"{first_name} {last_name}"

def format_name(full_name: str):
    return full_name.title()


first_name = 'srivatsan'
last_name = 'n'
full_name = merge_name(first_name, last_name)
print(full_name)

full_name = merge_name(first_name)
print(full_name)
print(format_name(full_name))

# *args
def print_numbers(*numbers):
    print(type(numbers))
    print(numbers)

print_numbers(1,2)

# **kwargs
def print_details(**details):
    print(type(details))
    print(details)

print_details(first_name = "srivatsan", last_name="n")