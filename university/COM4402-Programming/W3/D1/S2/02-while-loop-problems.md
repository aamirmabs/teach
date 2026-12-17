# `while` Loop Practice Problems

1. **Countdown to Launch**
   Ask the user for a starting number. Use a `while` loop to count down to 1 and then print `"Lift off!"`. Stop exactly at 1.

2. **Sum Until Zero (Sentinel)**
   Keep asking the user for integers. Add them to a running total. When the user enters `0`, stop and print the total. Use `while True:` with `break`.

3. **Password Checker (Do-While Style)**
   Store `correct_password = "python123"`. Repeatedly ask `"Enter password:"`. If it matches, print `"Access granted"` and stop; otherwise print `"Try again"`. Must run at least once using `while True:` and `break`.

4. **Guess the Secret Number**
   Set `secret = 17`. Ask the user to guess the number. While the guess is wrong, tell them `"Too high"` or `"Too low"` and ask again. When correct, print `"Well done"` and stop.

5. **Menu Loop – Simple Calculator**
   Show a menu repeatedly:
   `1. Add`, `2. Subtract`, `0. Exit`.
   If user chooses 1 or 2, ask for two numbers and print the result. Keep showing the menu **until** the user chooses 0.

6. **Input Validation (Positive Integer)**
   Using a do-while style loop (`while True:`):
   Ask the user for a positive integer. If they enter a value ≤ 0, show an error and ask again. Only stop when a valid value is entered, then print `"You entered: X"`.

7. **Average of Marks Until -1**
   Repeatedly ask for a mark (0–100). Use `-1` to mean “no more marks”. Using `while True:`, stop at `-1` and then print how many marks were entered and their average. Do not include `-1` in the calculations.

8. **Limited Login Attempts**
   Store a username and password. Allow up to **3 attempts** to log in using a `while` loop. If the user logs in correctly, print `"Login successful"` and stop early. If they fail 3 times, print `"Account locked"`.

9. **Bank Balance Simulator**
   Start with a balance of 100. In a `while` loop, ask the user to enter a withdrawal amount. Subtract from the balance if there is enough money; otherwise print `"Insufficient funds"`. Stop the loop when the user enters 0 **or** when the balance reaches 0.

10. **Text Menu with Do-While Style**
    Implement a menu that always shows at least once using `while True:`:
    `1. Enter name`, `2. Show last name entered`, `0. Exit`.
    Option 1 asks for and stores a name; option 2 prints it (or a message if none yet). Option 0 exits with `break`.
