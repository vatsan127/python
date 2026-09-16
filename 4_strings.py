# String
firstName = "Srivatsan"
lastName = "N"

# String concatenate
print(firstName + lastName)

# String Formatting
fullName = f'{firstName} {lastName}'
print(fullName)
print(f'Hey {fullName}')

sentence = '''Hello
Good Morning
'''
print(sentence)

# length
print(len(fullName))

print(fullName[0])
print(fullName[-1])

# substring
print(fullName[:])
print(fullName[3:])
print(fullName[3:-1])
print(fullName[-1:-1])

sliced_var = fullName[1:-1]
print(id(fullName))
print(id(sliced_var))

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
