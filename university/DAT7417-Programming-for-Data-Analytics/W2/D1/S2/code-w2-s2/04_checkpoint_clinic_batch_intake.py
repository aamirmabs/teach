# Checkpoint: clinic batch intake (Part 2, deck 02)
# Check values: inputs 0, 3, 120, 150, 141 -> the message appears once, then
#   Logged 3 patients | High BP alerts: 2
# Inputs 2, 139, 140 -> Logged 2 patients | High BP alerts: 1
num_patients = int(input("How many patients to log? "))
while num_patients <= 0:
    print("Please enter a positive number.")
    num_patients = int(input("How many patients to log? "))

high_bp_count = 0
for i in range(1, num_patients + 1):
    bp = int(input(f"Patient {i} systolic BP: "))
    if bp >= 140:
        high_bp_count = high_bp_count + 1

print(f"Logged {num_patients} patients | High BP alerts: {high_bp_count}")
