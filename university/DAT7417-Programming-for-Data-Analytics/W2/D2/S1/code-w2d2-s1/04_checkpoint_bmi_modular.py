# Checkpoint: the BMI classifier split into two functions.
# Check values: 72 and 1.75 give BMI: 23.5 - Category: Healthy
#               50 and 1.8 give BMI: 15.4 - Category: Underweight
#               80 and 1.75 give BMI: 26.1 - Category: Overweight
#               95 and 1.7 give BMI: 32.9 - Category: Obese
def calculate_bmi(weight_kg, height_m):
    # Work out BMI and hand it back, rounded to 1 decimal place.
    return round(weight_kg / (height_m * height_m), 1)


def classify_bmi(bmi):
    # Turn a BMI number into a category word.
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25.0:
        return "Healthy"
    elif bmi < 30.0:
        return "Overweight"
    else:
        return "Obese"


weight_kg = float(input("Weight (kg): "))
height_m = float(input("Height (m): "))
bmi = calculate_bmi(weight_kg, height_m)
print(f"BMI: {bmi} - Category: {classify_bmi(bmi)}")
