print("===== CAFE MANAGEMENT SYSTEM =====")

menu = {
    1: ("Tea", 10),
    2: ("Coffee", 20),
    3: ("Sandwich", 50),
    4: ("Pizza", 100),
    5: ("Burger", 60)
}

print("\n----- CAFE MENU -----")

for key, value in menu.items():
    print(key, value[0], "Rs.", value[1])

total = 0

n = int(input("\nEnter number of items: "))

for i in range(n):
    choice = int(input("Enter item number: "))
    quantity = int(input("Enter quantity: "))

    if choice in menu:
        item, price = menu[choice]
        amount = price * quantity
        total += amount
        print(item, "=", amount, "Rs.")
    else:
        print("Invalid item!")

print("\n----- BILL -----")
print("Total Amount:", total, "Rs.")
print("Thank You! Visit Again.")
