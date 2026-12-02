profits=[100, 180, 260, 310, 40, 535, 695]

max_profit=profits[0]

for i in profits:
    if i > max_profit:
        max_profit=i
else:
    pass        

print("The maximum profit is:", max_profit)