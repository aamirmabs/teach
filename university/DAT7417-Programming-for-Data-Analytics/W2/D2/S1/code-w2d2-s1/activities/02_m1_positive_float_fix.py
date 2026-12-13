# M1: this file has 2 problems. One makes it ask for ever; stop it with the red square.
# Check values: type -5, then 0, then 12.5
# Expected: the message appears twice, then: Double: 25.0
def get_positive_float(prompt):
    value = float(input(prompt))
    while value <= 0:
        print("Please enter a positive number.")
        float(input(prompt))
    print(value)


price = get_positive_float("Price: ")
print("Double:", price * 2)
