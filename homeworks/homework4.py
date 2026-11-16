print("Power Calculator")
base = int(input("Enter the base number:"))
exponent = int(input("Enter the exponent:"))

result = 1

for i in range(1, exponent + 1):
    result = result * base
    print("Step", i, ":", result) 

print(base, "to the power", exponent, "is", result)
