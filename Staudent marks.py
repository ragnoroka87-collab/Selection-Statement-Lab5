marks = [95, 67, 120, 45, -5, 88, 76, 67, 100]

# Remove invalid marks
valid_marks = [m for m in marks if 0 <= m <= 100]
print("Valid Marks:", valid_marks)

# Average
avg = sum(valid_marks) / len(valid_marks)
print("Average Marks:", avg)

# Topper(s)
top = max(valid_marks)
toppers = [m for m in valid_marks if m == top]
print("Topper Marks:", toppers)

# Grade based on average
if avg >= 90:
    grade = "A+"
elif avg >= 75:
    grade = "A"
elif avg >= 60:
    grade = "B"
elif avg >= 50:
    grade = "C"
else:
    grade = "D"

print("Grade:", grade)