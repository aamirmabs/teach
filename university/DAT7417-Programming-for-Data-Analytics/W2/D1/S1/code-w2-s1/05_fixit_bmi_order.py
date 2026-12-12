# Fix-it: 1 problem. The file runs without any error, but one answer is wrong.
# Check values: 72, 1.75 should give Healthy. 80, 1.75 should give Overweight.
weight_kg = float(input("Weight (kg): "))
height_m = float(input("Height (m): "))
bmi = weight_kg / (height_m * height_m)

if bmi < 18.5:
    category = "Underweight"
elif bmi < 30.0:
    category = "Overweight"
elif bmi < 25.0:
    category = "Healthy"
else:
    category = "Obese"

print(f"BMI: {bmi:.1f} - Category: {category}")
