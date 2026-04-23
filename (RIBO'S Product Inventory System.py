
print("Ribo's Product Inventory System")
# two lists (arrays) to store product names and prices
product_names = []
product_prices = []


def add_product():
    # add a new product and price
    name = input("Enter product name: ").strip()
    try:
        price = float(input("Enter product price: "))
        product_names.append(name)
        product_prices.append(price)
        print(f"{name} added!\n")
    except ValueError:
        print("That's not a valid number.\n")


def display_products():
    # show all products in the list
    if not product_names:
        print("No products yet.\n")
        return
    print("\n--- Product List ---")
    for i in range(len(product_names)):
        print(f"{i + 1}. {product_names[i]} - ₱{product_prices[i]:.2f}")
    print("--------------------\n")


def search_product():
    # find a product by its name
    name = input("Enter product name to search: ").strip()
    if name in product_names:
        i = product_names.index(name)
        print(f"Found: {product_names[i]} - ₱{product_prices[i]:.2f}\n")
    else:
        print("Product not found.\n")


def update_price():
    # change the price of an existing product
    name = input("Enter product name to update: ").strip()
    if name in product_names:
        i = product_names.index(name)
        try:
            new_price = float(input(f"Enter new price for {name}: "))
            product_prices[i] = new_price
            print(f"Updated price for {name}.\n")
        except ValueError:
            print("Not a valid number.\n")
    else:
        print("Product not found.\n")


def delete_product():
    # remove a product from the list
    name = input("Enter product name to delete: ").strip()
    if name in product_names:
        i = product_names.index(name)
        del product_names[i]
        del product_prices[i]
        print(f"{name} deleted.\n")
    else:
        print("Product not found.\n")


def show_stats():
    # show average, lowest, and highest price
    if not product_prices:
        print("Nothing to check.\n")
        return
    mean_price = sum(product_prices) / len(product_prices)
    min_price = min(product_prices)
    max_price = max(product_prices)
    print("--- Price Stats ---")
    print(f"Average price: ₱{mean_price:.2f}")
    print(f"Lowest price: ₱{min_price:.2f}")
    print(f"Highest price: ₱{max_price:.2f}")
    print("-------------------\n")


def total_price():
    # add up all the prices
    if not product_prices:
        print("Nothing to total.\n")
        return
    total = sum(product_prices)
    print(f"Total value: ₱{total:.2f}\n")


def menu():
    # main menu, keeps running until exit
    while True:
        print("========= PRODUCT MENU =========")
        print("1. Add product")
        print("2. Display products")
        print("3. Search product")
        print("4. Update price")
        print("5. Delete product")
        print("6. Total price")
        print("7. Show stats (mean, min, max)")
        print("8. Exit")
        print("================================")
        choice = input("Enter your choice: ").strip()
        print()

        if choice == "1":
            add_product()
        elif choice == "2":
            display_products()
        elif choice == "3":
            search_product()
        elif choice == "4":
            update_price()
        elif choice == "5":
            delete_product()
        elif choice == "6":
            total_price()
        elif choice == "7":
            show_stats()
        elif choice == "8":
            print("Okay, bye!")
            break
        else:
            print("Invalid choice.\n")


# start the program
menu()

#Reflection
# A. I feel like I would use this example the most. I can see it being used in my day to day life. I think it also fits numpy because it involves more numbers that anything else.

# B. A 2D array helps keep product names and prices together. It makes adding, finding, and changing products much easier. This keeps the data neat and organized.


