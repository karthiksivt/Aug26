#Hotel Project


total = 0
items = []
print("Welcome to the Hotel Management System")
print("Here is the menu: ")
print("dosa - 50")
print("idli - 30")
print("vada - 20")

print("Once your order is done please type 'done' to finish your order")

while True:
    order = input("Please enter your order: ")
    if order == "done":
        print("Thank you for your order!")
        break
    if order == "dosa":
        total += 50
        items.append("dosa")
        print("You ordered dosa")
    elif order == "idli":
        total += 30
        items.append("idli")
        print("You ordered idli")
    elif order == "vada":
        total += 20
        items.append("vada")
        print("You ordered vada")
    else:
        print("The item is not available")


for item in items:
    print(f"You ordered {item}")

print(f"Your total bill is {total}")

