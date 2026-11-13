# Holiday Activiy Planner
print("Welcome To Holiday Activity Planner")
print(" 1 = Beach Holiday")
print(" 2 = Mountain Holiday")

choice = int(input("Enter 1 or 2:"))
if choice == 1:
    print("Beach Holiday is selected! Pick an activity:")
    print(" 1 = Swimming")
    print(" 2 = Sandcastle Building")
    beach_activity =int(input("Enter 1 or 2:"))
    if beach_activity == 1:
        print("Plan: Swimming , Best Time: Morning , Carry: Sunscreen and Water.")
    else:
        print("Plan: Sandcastle Building , Best Time: Evening , Carry: Bucket and Spade.")
elif choice == 2:
    print("Mountain Holiday is Selected! Pick an activity:")
    print(" 1 = Hiking")
    print(" 2 = Camping")
    mountain_activty = 1.
    if mountain_activty == 1:
       print("Plan: Hiking , Best For: Exploring , Carry: Hiking Bag.")
    else:
        print("Plan: Hiking , Best For: Nature stay , Carry: Tent and Flashlight.")
else:
    print("Invalid choice! Please enter mentioned choices.")
print("Your holiday Plan is ready! Enjoy your trip!")

