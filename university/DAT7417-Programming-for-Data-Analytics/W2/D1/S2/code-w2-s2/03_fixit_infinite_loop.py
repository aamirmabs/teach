# Fix-it: 1 problem. Run it, type 0, then type 5, and watch what happens.
# It never stops. Stop it with the red Stop square in the Run panel
# (Ctrl + F2 on Windows, Cmd + F2 on Mac).
# Goal: it asks again until you type a number above 0.
# Check values: 0 then 3 -> Logged 3
num_patients = int(input("How many patients to log? "))
while num_patients <= 0:
    print("Please enter a positive number.")
    answer = int(input("How many patients to log? "))

print("Logged", num_patients)
