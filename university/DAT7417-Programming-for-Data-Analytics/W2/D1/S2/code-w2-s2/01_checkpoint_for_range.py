# Checkpoint: for loops and range() (Part 2, deck 01)
# Check values: 0 1 2 3 4, then 1 2 3 4 5, then 0 5 10 15, then 10 7 4 1, then 15
# (each number is on its own line, and the last line is the total, 15)
for i in range(5):
    print(i)

for i in range(1, 6):
    print(i)

for i in range(0, 20, 5):
    print(i)

for i in range(10, 0, -3):
    print(i)

total = 0
for i in range(1, 6):
    total = total + i
print(total)
