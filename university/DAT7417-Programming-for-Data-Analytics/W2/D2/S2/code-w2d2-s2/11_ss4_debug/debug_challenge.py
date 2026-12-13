# Self-study 4: this file has 3 problems. A new one appears after each fix.
# After all three fixes the output is: Total: 12.5
service_fee = 1.50


def shipping_cost(rate=2.50, weight_kg):
    cost = rate * weight_kg
    service_fee = service_fee + 1
    cost = cost + service_fee
    print(cost)


total = shipping_cost(weight_kg=4)
print("Total:", total)
