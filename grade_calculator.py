subjects = 5
total = 0

for i in range(1, subjects + 1):
    marks = float(input(f"Enter marks for subject {i} (out of 100): "))
    total = total + marks

percentage = total / (subjects * 100) * 100

if percentage >= 80:
    grade = "A"
elif percentage >= 65:
    grade = "B"
elif percentage >= 50:
    grade = "C"
elif percentage >= 35:
    grade = "D"
else:
    grade = "Fail"

print("Total marks:", total, "out of", subjects * 100)
print("Percentage:", round(percentage, 2), "%")
print("Grade:", grade)
