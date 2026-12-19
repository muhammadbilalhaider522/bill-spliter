total = 100.0
share = round(total / 3, 2)
shares = [share, share, share]

print("Shares:", shares)           
# [33.33, 33.33, 33.33]
print("Sum:", sum(shares))     
 # 99.99
print("Missing:", round(total - sum(shares), 2))
# 0.01 (1 paisa lost!)

