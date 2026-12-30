import random

print("===== NUMBER GUESSING GAME =====")

secret_number = random.randint(1, 50)
attempts = 5
guess_count = 0

while guess_count < attempts:

    try:
        guess = int(input("\nGuess a number between 1 and 50: "))
        guess_count += 1

        if guess == secret_number:
            print("Congratulations! You guessed the correct number!")
            break

        else:
            difference = abs(secret_number - guess)

            if difference <= 3:
                print("Hint: ICE! You are very close!")

            elif difference <= 10:
                print("Hint: WARM! You are getting closer!")

            else:
                print("Hint: COLD! You are far away!")

            lives_left = attempts - guess_count

            print("Lives left:", end=" ")

            for i in range(lives_left):
                print("❤️", end=" ")

            print()

    except ValueError:
        print("Invalid input! Please enter a number.")
        continue

else:
    print("\nGAME OVER!")
    print("The secret number was:", secret_number)

print("\nThank you for playing!")