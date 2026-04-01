temps = [35, 42, 44, 46, 39, 41, 47, 30]

print("Hottest:", max(temps))
print("Coldest:", min(temps))

# Replace >45
for i in range(len(temps)):
    if temps[i] > 45:
        temps[i] = "Heat Alert"

# Extreme days >40
extreme = len([t for t in temps if isinstance(t, int) and t > 40])

print("Updated Temps:", temps)
print("Extreme Days:", extreme)