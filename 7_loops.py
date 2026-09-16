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
