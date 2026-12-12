# Checkpoint: BMI classifier (Part 1, deck 02)
# Check values (weight, height -> output):
#   72, 1.75 -> BMI: 23.5 - Category: Healthy
#   50, 1.8  -> BMI: 15.4 - Category: Underweight
#   80, 1.75 -> BMI: 26.1 - Category: Overweight
#   95, 1.7  -> BMI: 32.9 - Category: Obese
weight_kg = float(input("Weight (kg): "))
height_m = float(input("Height (m): "))
bmi = weight_kg / (height_m * height_m)

if bmi < 18.5:
    category = "Underweight"
elif bmi < 25.0:
    category = "Healthy"
elif bmi < 30.0:
    category = "Overweight"
else:
    category = "Obese"

print(f"BMI: {bmi:.1f} - Category: {category}")
