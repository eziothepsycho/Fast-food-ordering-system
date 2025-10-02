import sys

cart = []

# Menus moved outside loop
featured_favorites = {
    1: ("Spicy McCrispy", 120),
    2: ("Big Mac", 150),
    3: ("Chicken McNuggets", 100),
    4: ("Quarter Pounder With Cheese", 160),
    5: ("McCafe Iced Coffee", 90),
    6: ("Egg McMuffin", 110),
    7: ("Sausage Burrito", 95)
}
extra_value_meals_breakfast = {
            1: ("Sausage McMuffin with Egg Meal", 100),
            2: ("Egg McMuffin Meal", 100),
            3: ("Bacon, Egg & Cheese Biscuit Meal", 100),
            4: ("Sausage Biscuit with Egg Meal", 100),
            5: ("Sausage, Egg & Cheese McGriddles Meal", 100),
            6: ("Bacon, Egg & Cheese McGriddles Meal", 100),
            7: ("Sausage Burrito Meal", 100),
            8: ("Bacon, Egg & Cheese Bagel Meal", 100),
            9: ("Steak, Egg & Cheese Bagel Meal", 100)
        }
extra_value_meals_lunch_dinner = {
            1: ("Big Mac Meal", 100),
            2: ("Quarter Pounder with Cheese Meal", 100),
            3: ("Bacon Quarter Pounder with Cheese Meal", 100),
            4: ("Quarter Pounder with Cheese Deluxe Meal", 100),
            5: ("Double Quarter Pounder with Cheese Meal", 100),
            6: ("Cheese Burger Meal", 100),
            7: ("10 piece Chicken McNuggets Meal", 100),
            8: ("McCrispy Meal", 100),
            9: ("Spicy McCrispy Meal", 100),
            10: ("Deluxe McCrispy Meal", 100),
            11: ("Spicy Deluxe McCrispy Meal", 100),
            12: ("McCrispy Strips Meal", 100),
            13: ("Ranch Snack Wrap Meal", 100),
            14: ("Spicy Ranch Snack Wrap Meal", 100),
            15: ("Ranch & Spicy Snack Wrap Meal", 100),
            16: ("Filet-O-Fish Meal", 100),
        }

while True:
    # Main Menu
    print("---------McDonald's Menu---------")
    print("1. Featured Favorites")
    print("2. Extra Value Meals")
    print("3. Special Edition Gold")
    print("4. Happy Meal")
    print("5. Snack Wrap")
    print("6. McValue")
    print("7. Breakfast")
    print("8. Burgers")
    print("9. Chicken & Fish sandwiches")
    print("10. McNuggets & McCrispy Strips")
    print("11. Fries & Sides")
    print("12. Sweets & Treats")
    print("13. McCafe Coffees")
    print("14. Beverages")
    print("0. Exit")
    print("--------------------------------")

    try:
        menu_choice = int(input("Enter any category from above [1-14 only] [0 to exit]: "))
        match menu_choice:
            case 0:
                sys.exit("Exiting program...")

            case 1:
                while True:
                    print("\n----------You chose Featured Favorites!------------")
                    for key, (item, price) in featured_favorites.items():
                        print(f"{key}. {item} - ₱{price}")
                    try:
                        print("\nPlease enter your order to add to cart.")
                        user_input = input("Enter your order [x to exit] [y to show the cart]: ")

                        if user_input.lower() == 'x':
                            exit_choices = input("\nAre you sure you want to exit? (yes/no):")
                            if exit_choices.lower() == "yes":
                                break
                            else:
                                continue

                        elif user_input.lower() == 'y':
                            print("\nYour current cart:")
                            if not cart:
                                print("Cart is empty.")
                            else:
                                for name, qty, total in cart:
                                    print(f"- {qty} x {name} = ₱{total}")
                                total_order = sum(total for _, _, total in cart)
                                print(f"\nTotal amount: ₱{total_order}")
                            continue

                        ff_option = int(user_input)
                        if ff_option == 0:
                            print("\nBack to menu...")
                            continue
                        elif ff_option in featured_favorites:
                            item_name, item_price = featured_favorites[ff_option]
                            quantity = int(input(f"How many '{item_name}' would you like to order? "))
                            subtotal = item_price * quantity

                            found = False
                            for i in range(len(cart)):
                                name, qty, total = cart[i]
                                if name == item_name:
                                    new_qty = qty + quantity
                                    new_total = item_price * new_qty
                                    cart[i] = (name, new_qty, new_total)
                                    found = True
                                    break
                            if not found:
                                cart.append((item_name, quantity, subtotal))

                            print(f"\nAdded {quantity} x {item_name} to cart. Subtotal: ₱{subtotal}")
                            print("\nCart:")
                            for name, qty, total in cart:
                                print(f"- {qty} x {name} = ₱{total}")
                            total_order = sum(total for _, _, total in cart)
                            print(f"\nTotal amount: ₱{total_order}")
                            user_checkout = input("Do you want to checkout? (yes/no):")
                            if user_checkout.lower() == 'yes':
                                print("-----------YOUR RECEIPT------------")
                                print("Your ordered:")
                                for name, qty, total in cart:
                                    print(f"Items: {qty}x {name}")
                                print(f"\nTotal amount: ₱{total_order}")
                                print("THANK YOU FOR ORDERING! HAVE A NICE DAY!")
                                print("-----------------------------------")
                                cart.clear()
                                continue
                            else:
                                continue
                        else:
                            print("\nInvalid input. Please enter a number from 1 to 7.")
                    except ValueError:
                        print("Invalid input. Please enter numbers only.")
            case _:
                print("Option not yet implemented!")
    except ValueError:
        print("Invalid input. Please enter numbers only.")
