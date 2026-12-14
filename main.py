
menu = {
    1: {"name": "Burger", "price": 120},
    2: {"name": "Pizza", "price": 250},
    3: {"name": "Pasta", "price": 180},
    4: {"name": "Sandwich", "price": 100},
    5: {"name": "French Fries", "price": 80}
}

order = []


def display_menu():
    print("\n===== RESTAURANT MENU =====")
    for item_id, item in menu.items():
        print(f"{item_id}. {item['name']} - Rs.{item['price']}")


def place_order():
    display_menu()

    try:
        choice = int(input("\nEnter item number (0 to finish): "))

        while choice != 0:
            if choice in menu:
                quantity = int(input("Enter quantity: "))

                if quantity > 0:
                    item = menu[choice]
                    order.append({
                        "name": item["name"],
                        "price": item["price"],
                        "quantity": quantity
                    })
                    print(f"{item['name']} added to your order.")
                else:
                    print("Quantity must be greater than zero.")
            else:
                print("Invalid item number.")

            choice = int(input("\nEnter another item number (0 to finish): "))

    except ValueError:
        print("Please enter a valid number.")


def view_order():
    if not order:
        print("\nYour order is empty.")
        return

    print("\n===== YOUR ORDER =====")
    for item in order:
        subtotal = item["price"] * item["quantity"]
        print(
            f"{item['name']} x {item['quantity']} "
            f"= Rs.{subtotal}"
        )


def generate_bill():
    if not order:
        print("\nNo items ordered yet.")
        return

    total = sum(
        item["price"] * item["quantity"] for item in order
    )

    print("\n===== FINAL BILL =====")
    view_order()
    print("----------------------")
    print(f"Total Amount: Rs.{total}")
    print("Thank you for visiting!")


def main():
    while True:
        print("\n===== RESTAURANT MANAGEMENT SYSTEM =====")
        print("1. View Menu")
        print("2. Place Order")
        print("3. View Order")
        print("4. Generate Bill")
        print("5. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                display_menu()
            elif choice == 2:
                place_order()
            elif choice == 3:
                view_order()
            elif choice == 4:
                generate_bill()
            elif choice == 5:
                print("Thank you!")
                break
            else:
                print("Invalid choice. Try again.")

        except ValueError:
            print("Please enter a valid number.")


if __name__ == "__main__":
    main()
