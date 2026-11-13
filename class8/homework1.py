num1 = int(input("enter 5"))
num2 = int(input("enter 6"))
num3 = int(input("enter 7"))
if (num3 >= num1 and num3 >= num2):
    print("num3 is the biggest")
else:
    print("num3 is the smallest")
if (num1 <= num3 and num1 <= num2):
    print("num1 is the smallest")
else:
    print("num1 is the biggest")
if (num2 >= num1 and num2 <= num3):
    print("num2 is in middle")
else:
    print("num2 is not defined")
