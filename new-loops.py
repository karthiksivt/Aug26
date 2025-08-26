total = 0 
items =[]

print("Welcome to the Hotel")
print("Menu : ")
print("Dosa - rs:30")
print("Idly - rs:25")
print("Upma - rs:15")

print(" Please type done once your order is finished")

while True:
    order = input("Enter your order: ")

    if order == "done":
        break
    elif order == "Dosa":
        total = total + 30
        items.append("Dosa")
        print("Dosa is added")
    elif order == "Idly":
        total = total + 25
        items.append("Idly")
        print("Idly is added")
    elif order == "Upma":
        total = total + 15
        items.append("Upma")
        print("Upma is added")
    else:
        print("Your item is not available")

print("Here is your order: ")
for i in items:
    print(i)

print(total)