prices = [1200, 2500, 1200, 800, 1500, 2500]

# Remove duplicates
prices = list(set(prices))
print("Unique prices:", prices)

total = sum(prices)
print("Total:", total)

# Discount
if total > 5000:
    total *= 0.90
    print("10% discount applied")

# GST 18%
gst = total * 0.18
final_amount = total + gst

print("Final Payable Amount:", final_amount)