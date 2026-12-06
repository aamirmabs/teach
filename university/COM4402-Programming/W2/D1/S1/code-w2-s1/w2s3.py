"""
COM4402 – Decision-Making in Python
Follow-along code for the lesson on if / elif / else and nested conditions.

Use this file in class by uncommenting the sections you want to demonstrate.
Each section corresponds roughly to a slide/activity.
"""

# ---------------------------------------------------------
# 0. Basic Pass / Fail example
# ---------------------------------------------------------
# Pseudocode:
# BEGIN
#   INPUT score
#   IF score >= 40 THEN
#       OUTPUT "Pass"
#   ELSE
#       OUTPUT "Fail"
#   ENDIF
# END

# score = int(input("Enter score: "))
#
# if score >= 40:
#     print("Pass")
# else:
#     print("Fail")


# ---------------------------------------------------------
# 1. Activity 1 – Even or Odd
# ---------------------------------------------------------
# Pseudocode:
# BEGIN
#   INPUT number
#   IF number is even THEN
#       OUTPUT "Even"
#   ELSE
#       OUTPUT "Odd"
#   ENDIF
# END

# number = int(input("Enter an integer: "))
#
# # number % 2 gives remainder after dividing by 2
# if number % 2 == 0:
#     print("Even")
# else:
#     print("Odd")


# ---------------------------------------------------------
# 2. if / elif / else – simple grade classification
# ---------------------------------------------------------
# Pseudocode:
# BEGIN
#   INPUT score
#   IF score >= 70 THEN
#       grade = "Distinction"
#   ELSEIF score >= 40 THEN
#       grade = "Pass"
#   ELSE
#       grade = "Fail"
#   ENDIF
#   OUTPUT grade
# END

# score = int(input("Enter score (0–100): "))
#
# if score >= 70:
#     grade = "Distinction"
# elif score >= 40:
#     grade = "Pass"
# else:
#     grade = "Fail"
#
# print("Your grade is:", grade)


# ---------------------------------------------------------
# 3. Activity 2 – Finer grade classification (A–D, Fail)
# ---------------------------------------------------------
# Requirements:
#   80–100 → A
#   70–79  → B
#   60–69  → C
#   50–59  → D
#   < 50   → Fail

# score = int(input("Enter score (0–100): "))
#
# if score >= 80:
#     grade = "A"
# elif score >= 70:
#     grade = "B"
# elif score >= 60:
#     grade = "C"
# elif score >= 50:
#     grade = "D"
# else:
#     grade = "Fail"
#
# print("Your grade is:", grade)


# ---------------------------------------------------------
# 4. Nested if – Pass with merit
# ---------------------------------------------------------
# Pseudocode:
# BEGIN
#   INPUT score
#   IF score >= 40 THEN
#       IF score >= 70 THEN
#           OUTPUT "Pass with merit"
#       ELSE
#           OUTPUT "Pass"
#       ENDIF
#   ELSE
#       OUTPUT "Fail"
#   ENDIF
# END

# score = int(input("Enter score (0–100): "))
#
# if score >= 40:
#     if score >= 70:
#         print("Pass with merit")
#     else:
#         print("Pass")
# else:
#     print("Fail")


# ---------------------------------------------------------
# 5. Login system – nested if
# ---------------------------------------------------------
# Pseudocode:
# BEGIN
#   INPUT username
#   INPUT password
#   IF username == "admin" THEN
#       IF password == "secret" THEN
#           OUTPUT "Login successful"
#       ELSE
#           OUTPUT "Wrong password"
#       ENDIF
#   ELSE
#       OUTPUT "Unknown username"
#   ENDIF
# END

# username = input("Enter username: ")
# password = input("Enter password: ")
#
# if username == "admin":
#     if password == "secret":
#         print("Login successful")
#     else:
#         print("Wrong password")
# else:
#     print("Unknown username")


# ---------------------------------------------------------
# 6. Login system – combined condition (and)
# ---------------------------------------------------------
# Pseudocode:
# IF username == "admin" AND password == "secret" THEN
#   OUTPUT "Login successful"
# ELSE
#   OUTPUT "Login failed"
# ENDIF

# username = input("Enter username: ")
# password = input("Enter password: ")
#
# if username == "admin" and password == "secret":
#     print("Login successful")
# else:
#     print("Login failed")


# ---------------------------------------------------------
# 7. Activity 4 – Login variants (two valid users)
# ---------------------------------------------------------
# Requirements:
#   - If username == "admin" → "Welcome, admin."
#   - If username == "student" → "Welcome, student."
#   - Otherwise → "Unknown user."

# username = input("Enter username: ")
#
# if username == "admin":
#     print("Welcome, admin.")
# elif username == "student":
#     print("Welcome, student.")
# else:
#     print("Unknown user.")


# ---------------------------------------------------------
# 8. Common pitfalls demonstration (commented examples)
# ---------------------------------------------------------

# Mistake: using = instead of == in a condition
# score = 50
# if score = 50:   # ❌ SYNTAX ERROR – cannot use = in if condition
#     print("Score is 50")

# Correct:
# if score == 50:  # ✅ comparison
#     print("Score is 50")


# ---------------------------------------------------------
# 9. Mini design task – Ticket price classifier
# ---------------------------------------------------------
# Requirements:
#   Age < 12   → "Child ticket"
#   12–17      → "Teen ticket"
#   18+        → "Adult ticket"

# age = int(input("Enter your age: "))
#
# if age < 12:
#     print("Child ticket")
# elif age < 18:  # if we get here, age is at least 12
#     print("Teen ticket")
# else:
#     print("Adult ticket")


# ---------------------------------------------------------
# 10. Mini design task – Temperature classifier
# ---------------------------------------------------------
# Requirements:
#   temp < 0    → "Freezing"
#   0–19        → "Cold"
#   20–29       → "Warm"
#   30+         → "Hot"

# temp = float(input("Enter temperature in °C: "))
#
# if temp < 0:
#     print("Freezing")
# elif temp < 20:
#     print("Cold")
# elif temp < 30:
#     print("Warm")
# else:
#     print("Hot")


# ---------------------------------------------------------
# End of follow-along file
# ---------------------------------------------------------
