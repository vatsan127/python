print('Hello World')

"""
This is the first file for python basics 
"""

# String
firstName = "Srivatsan"
lastName = "N"

# String concatenate
print(firstName + lastName)

# String Formatting
fullName = f'{firstName} {lastName}'
print(fullName)

# length
print(len(fullName))

# substring
print(fullName[:])
print(fullName[3:])
print(fullName[3:-1])
print(fullName[-1:-1])

x = input("Enter a number x >> ")
print(f' Type of x is {type(x)}')
print('Value x + 5: ' , int(x)+5)

# Regular division (always float)
result = 5 / 2   
print(result)

# Integer division (rounds down)
result = 5 // 2
print(result)

print(f'Hey {fullName}')

text = "Python Programming"

print(text.lower())      # "python programming"
print(text.upper())      # "PYTHON PROGRAMMING"
print(text.title())      # "Python Programming"


messy = "  hello world  "
print(messy.strip())     # "hello world" (removes whitespace)

price = "$19.99"
print(price.strip("$"))  # "19.99"


message = "I love Python programming with Python"

# Check if something exists
print("Python" in message)        # True
print(message.startswith("I"))   # True
print(message.endswith("Python")) # True

# Find position
print(message.find("Python"))     # 7 (first occurrence)
print(message.count("Python"))    # 2 (number of times)

# Replace
new_message = message.replace("Python", "JavaScript")
print(new_message)  # "I love JavaScript programming with JavaScript"


score = 85

if score >= 90:
    print("A - Excellent!")
elif score >= 80:
    print("B - Good job!")
elif score >= 70:
    print("C - Keep it up!")
else:
    print("F - Need improvement")

# Print numbers 0 through 4
for i in range(5):
    print(i)

# Count from 1 to 5
for i in range(1, 6):
    print(i)
# Output: 1, 2, 3, 4, 5

# Count by 2s
for i in range(0, 10, 2):
    print(i)
# Output: 0, 2, 4, 6, 8

name = "Python"
for letter in name:
    print(letter)


colors = ["red", "blue", "green"]
for color in colors:
    print(f"I like {color}")


count = 0
while count < 5:
    print(f"Count is {count}")
    count = count + 1  # Increase count by 1

