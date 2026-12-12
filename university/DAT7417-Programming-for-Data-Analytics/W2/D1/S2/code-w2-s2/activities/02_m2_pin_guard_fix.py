# Medium task M2: PIN guard fix-it. This file has 2 problems.
# One makes the program ask for ever. The other gives no error, only a wrong result.
# Check values: three wrong PINs -> Account Locked (and exactly 3 prompts).
#               4821 on the third try -> Access Granted.
# If it asks for ever, stop it with the red Stop square in the Run panel.
correct_pin = "4821"
attempts = 0
pin = ""

while pin != correct_pin and attempts <= 3:
    pin = input("PIN: ")

if pin == correct_pin:
    print("Access Granted")
else:
    print("Account Locked")
