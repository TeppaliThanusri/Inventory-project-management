
inventory = ["apple","mango","pineapple","watermelon","orange",
             "guava","cherry","strawberry","blueberry"]
price = [10,20,30,40,50,60,70,80,90]
quantity = [10,10,10,10,10,10,10,10,10]

cart = []
cart_price = []
customers = []

total_revenue = 0

while True:
    print("\n*** INVENTORY MANAGEMENT ***")
    print("1. Owner")
    print("2. Customer")
    print("3. Exit")

    role = int(input("Select role: "))

    if role == 1:
        while True:
            print("\n*** OWNER MENU ***")
            print("1. Add Item")
            print("2. Remove Item")
            print("3. Update Price")
            print("4. View Inventory")
            print("5. View Customers details")
            print("6. View Revenue")
            print("7. Exit Owner")

            choice = int(input("Enter choice: "))

            if choice == 1:
                item = input("Enter item name: ")
                p = int(input("Enter price: "))
                q = int(input("Enter quantity: "))
                inventory.append(item)
                price.append(p)
                quantity.append(q)
                print("Item added successfully")

            elif choice == 2:
                item = input("Enter item name to remove: ")
                if item in inventory:
                    i = inventory.index(item)
                    inventory.pop(i)
                    price.pop(i)
                    quantity.pop(i)
                    print("Item removed")
                else:
                    print("Item not found")

            elif choice == 3:
                item = input("Enter item name to update price: ")
                if item in inventory:
                    i = inventory.index(item)
                    price[i] = int(input("Enter new price: "))
                    print("Price updated successfully")
                else:
                    print("Item not found")

            elif choice == 4:
                for i in range(len(inventory)):
                    #print(inventory[i]," "*10,price[i]," "*10,quantity[i])
                    print(inventory[i], " "*(12-len(inventory[i])),price[i], " "*(8-len(str(price[i]))),quantity[i])

            elif choice == 5:
                print("Customer details")
                print("customer name:",customer_name)
                print("phone num:",customer_ph_num)
            
                print("Total bill:",bill)
                

            elif choice == 6:
                print("Total Revenue:", total_revenue)

            elif choice == 7:
                break

            else:
                print("Invalid choice")

    elif role == 2:
        
        customer_name = input("Enter customer name: ")
        customer_ph_num=input("enter phone number:")
        customers.append(customer_name)

        while True:
            print("\n*** CUSTOMER MENU ***")
            print("1. Add to Cart")
            print("2. Remove from Cart")
            print("3. View Cart")
            print("4. Billing")
            print("5. Exit Customer")

            choice = int(input("Enter choice: "))

            if choice == 1:
                item = input("Enter item name: ")
                if item in inventory:
                    i = inventory.index(item)
                    if quantity[i] > 0:
                        cart.append(item)
                        cart_price.append(price[i])
                        quantity[i] -= 1
                        print("Item added to cart")
                    else:
                        print("Out of stock")
                else:
                    print("Item not available")

            elif choice == 2:
                item = input("Enter item name to remove: ")
                if item in cart:
                    i = cart.index(item)
                    cart.pop(i)
                    cart_price.pop(i)
                    quantity[inventory.index(item)] += 1
                    print("Item removed from cart")
                else:
                    print("Item not in cart")

            elif choice == 3:
                print("Your Cart:", cart)

            elif choice == 4:
                bill = sum(cart_price)
                total_revenue += bill
                print("\nCustomer Name:", customer_name)
                print("Total Bill:", bill)
                cart.clear()
                cart_price.clear()

            elif choice == 5:
                break

            else:
                print("Invalid choice")

    elif role == 3:
        print("Thank you for shopping ")
        break

    else:
        print("Invalid role")
