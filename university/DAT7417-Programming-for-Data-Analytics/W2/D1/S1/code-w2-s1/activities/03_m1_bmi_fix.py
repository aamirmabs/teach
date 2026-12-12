# Medium task M1: BMI fix-it. This file has 3 problems.
# A new problem may appear after each fix, and one problem gives no error at all.
# Check values: 72, 1.75 -> Healthy. 50, 1.8 -> Underweight. 95, 1.7 -> Obese.
weight_kg = float(input("Weight (kg): "))
height_m = float(input("Height (m): "))
bmi = weight_kg / (height_m * height_m)

if bmi < 18.5
    category = "Underweight"
elif bmi < 30.0:
    category = "Overweight"
elif bmi < 25.0:
    category = "Healthy"
else:
    category = "Obese"

print(f"BMI: {bmi:.1f} - Category: {catagory}")
