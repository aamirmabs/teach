# Warm-up: a menu that keeps asking until the user chooses to quit.
# Check values: type 1, then 1, then 2.
# Expected output: Hello, Hello, Bye (one word per line).
while True:
    choice = input("1 = say hello, 2 = quit: ")
    if choice == "2":
        break
    print("Hello")
print("Bye")
