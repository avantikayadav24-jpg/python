print("===== SHOPPING DISCOUNT CALCULATOR =====")

while True:
    try:
        bill = float(input("Enter total shopping bill: "))
        discount = float(input("Enter discount percentage: "))
        people = int(input("Enter number of people: "))

        if bill < 0 or discount < 0 or discount > 100:
            raise ValueError("Invalid bill or discount!")

        if people == 0:
            raise ZeroDivisionError

    except ValueError:
        print("Error: Please enter valid numbers!")

    except ZeroDivisionError:
        print("Error: Number of people cannot be zero!")

    else:
        final_bill = bill - (bill * discount / 100)
        share = final_bill / people

        print("\n===== BILL DETAILS =====")
        print("Original Bill:", bill)
        print("Discount:", discount, "%")
        print("Final Bill:", final_bill)
        print("Each Person Pays:", round(share, 2))

        break

    finally:
        print("Shopping calculator finished one attempt.")

print("\nThank you for using the calculator!")