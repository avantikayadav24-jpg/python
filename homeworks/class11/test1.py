num = "28"
guess = " "
atempts = 5

print(" Welcome to the word guessing game:")
print(" You have 5 atempts:")
print(" The number is between 1 to 30:")

guess = int(input("Enter your guess:"))

if guess == num :
    print("Correct guess , You won!")
else:
    print("Sorry! , You guessed wrong ,")
    atempts = atempts - 1
while guess == num:
    print("Correct guess , You guessed right")
for i in range(5):
    if guess != num:
        print("You lose")
if guess == num: 
      print("win")
else:
    print("lose")
      