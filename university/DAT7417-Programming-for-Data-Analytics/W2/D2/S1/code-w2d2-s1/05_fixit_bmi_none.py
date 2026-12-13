# Fix-it 2: this file has 1 problem. Run it and read the last line of the red text.
# After the fix, the output is: BMI: 23.5 - Category: Healthy
def calculate_bmi(weight_kg, height_m):
    print(round(weight_kg / (height_m * height_m), 1))


def classify_bmi(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25.0:
        return "Healthy"
    elif bmi < 30.0:
        return "Overweight"
    else:
        return "Obese"


bmi = calculate_bmi(72, 1.75)
print(f"BMI: {bmi} - Category: {classify_bmi(bmi)}")
