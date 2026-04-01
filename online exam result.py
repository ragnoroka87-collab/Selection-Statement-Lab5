scores = [25, 32, 34, 55, 60, 29, 40, 80]

# Remove lowest 2
scores.sort()
scores = scores[2:]

# Grace marks
for i in range(len(scores)):
    if 30 <= scores[i] <= 35:
        scores[i] += 5

# Count pass (>=40)
passed = len([s for s in scores if s >= 40])

print("Updated Scores:", scores)
print("Number of Students Passed:", passed)