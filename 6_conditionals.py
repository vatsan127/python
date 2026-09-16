score = 85

if score >= 90:
    print("A - Excellent!")
elif score >= 80:
    print("B - Good job!")
elif score >= 70:
    print("C - Keep it up!")
else:
    print("F - Need improvement")

# Ternary operator
result = "Pass" if score >= 40 else "Fail"
print(result)

print("Even" if score % 2 == 0 else "Odd")

age = 20
category = "Adult" if age >= 18 else "Minor"
print(category)

# Chained
grade = "A" if score >= 90 else "B" if score >= 80 else "C"
print(grade)
