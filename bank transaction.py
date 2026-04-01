transactions = [5000, -2000, 15000, -500, 12000, -7000]

# Total balance
balance = sum(transactions)
print("Total Balance:", balance)

# Largest withdrawal
withdrawals = [t for t in transactions if t < 0]
print("Largest Withdrawal:", min(withdrawals))

# Deposits > 10000
big_deposits = len([t for t in transactions if t > 10000])
print("Deposits > 10000:", big_deposits)