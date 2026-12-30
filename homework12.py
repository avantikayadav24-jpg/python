print("===== PARKING TICKET PAYMENT HELPER =====")

def calculate_change(paid, fee):
    return paid - fee

ticket_fee = 50
total_paid = 0

print("Parking Ticket Fee: Rs.", ticket_fee)
print("Accepted coins: 5, 10, 20, 50")

while total_paid < ticket_fee:

    try:
        coin = int(input("\nInsert a coin: "))

        if coin not in [5, 10, 20, 50]:
            print("Invalid coin! Try again.")
            continue

        total_paid += coin

        print("Total Paid: Rs.", total_paid)

        if total_paid >= ticket_fee:
            break

    except ValueError:
        print("Please enter a valid coin!")
        continue

change = calculate_change(total_paid, ticket_fee)

if change > 0:
    print("Your Change: Rs.", change)

else:
    pass

print("\n===== PAYMENT SUMMARY =====")
print("Ticket Fee: Rs.", ticket_fee)
print("Total Paid: Rs.", total_paid)
print("Change Returned: Rs.", change)
print("Parking Ticket Payment Successful!")