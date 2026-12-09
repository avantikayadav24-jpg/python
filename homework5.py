def customer_greeting():
    print("Welcome to the art supplies stores!")
    print("Take the items that you need.")

customer_greeting()

each_item_price = float(input("Enter the items in dollars:"))
purchased_items = int(input("Enter the numbers of items purchased:"))

def total_sum(price, items):
    total = price * items
    return total

total_money = total_sum(each_item_price, purchased_items)


rounded_amount = round(total_money, 2)
print("toal_money:", rounded_amount)

money_spent = float(input("Enter the money spented by the customer:"))

def calculate_change(spent, amount):
    change = spent - amount
    return change

change_left = calculate_change(rounded_amount, money_spent)
rounded_change = round(change_left, 2)

def greet_Thank_You(items):
    if items >= 6:
        return "Nice! You've selected lots of items."
    else:
        return "Thanks for comming, visit again!"

ending_message = greet_Thank_You(purchased_items)

print("")
print("=====BILL=====")
print("Each Item Price:", each_item_price)
print("Purchased Items", purchased_items)
print("Total Money", total_money)
print("Money Spent", money_spent)
print("Change Left", change_left)
print(ending_message)
print("========================")

