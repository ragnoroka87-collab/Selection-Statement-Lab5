stock = [0, 5, 12, 7, 0, 25, 3]

# Remove zero stock
stock = [s for s in stock if s != 0]

# Restock
for i in range(len(stock)):
    if stock[i] < 10:
        stock[i] += 50

# Total inventory
total_inventory = sum(stock)

print("Updated Stock:", stock)
print("Total Inventory:", total_inventory)