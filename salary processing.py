salaries = [15000, 30000, 60000, 52000, 8000, 75000]

# Remove below minimum wage (10000)
salaries = [s for s in salaries if s >= 10000]

# Bonus 5% if > 50000
for i in range(len(salaries)):
    if salaries[i] > 50000:
        salaries[i] *= 1.05

# Sort descending
salaries.sort(reverse=True)

print("Processed Salaries:", salaries)
print("Top 3 Highest Salaries:", salaries[:3])