import random
import math

print("===== RANDOM FUN CALCULATOR =====")

# 1. Generate a Lucky Number
lucky_number = random.randint(1, 100)
print("\nYour Lucky Number is:", lucky_number)

# 2. Choose a Random Activity
activities = ["Dancing", "Singing", "Drawing", "Playing", "Reading"]
activity = random.choice(activities)
print("Your Random Activity is:", activity)

# 3. Number Guessing Game
print("\n===== NUMBER GUESSING GAME =====")

secret_number = random.randint(1, 10)

try:
    guess = int(input("Guess a number between 1 and 10: "))

    if guess == secret_number:
        print("Congratulations! You guessed it right!")

    elif guess < secret_number:
        print("Too low! The number was:", secret_number)

    else:
        print("Too high! The number was:", secret_number)

except ValueError:
    print("Invalid input! Please enter a number.")

finally:
    print("Number guessing game ended.")

# 4. Math Module Functions
print("\n===== MATH MODULE =====")

try:
    num = float(input("Enter a decimal number: "))

    print("Ceil:", math.ceil(num))
    print("Floor:", math.floor(num))
    print("Absolute Value:", math.fabs(num))
    print("Copysign:", math.copysign(10, num))

    a = int(input("Enter first integer for GCD: "))
    b = int(input("Enter second integer for GCD: "))

    print("GCD:", math.gcd(a, b))

except ValueError:
    print("Invalid input! Please enter valid numbers.")

finally:
    print("\nThank you for using Random Fun Calculator!")