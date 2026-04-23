print("=== INVENTORY SYSTEM ===")

# Using lists to store product names and prices
product_names = []
product_prices = []

while True:
    print("\n[1] Add product")
    print("[2] Display all products")
    print("[3] Update a price")
    print("[4] Search for a product")
    print("[5] Exit")

    choice = input("Enter choice: ")

    # 1️⃣ Add product
    if choice == "1":
        name = input("Enter product name: ").strip()
        if name == "":
            print("Product name cannot be empty!")
            continue
        if name in product_names:
            print("Product already exists!")
            continue
        try:
            price = float(input("Enter product price: "))
            if price <= 0:
                print("Price cannot be less than or equal to 0!")
                continue
        except ValueError:
            print("Invalid input! Please enter a number.")
            continue
        
        # Using append() method
        product_names.append(name)
        product_prices.append(price)
        print(f"Added '{name}' with price {price:.2f}")

    # 2️⃣ Display all products
    elif choice == "2":
        if len(product_names) == 0:   # Using len() method
            print("No items yet!")
        else:
            print("=== PRODUCT LIST ===")
            # Using For Loop with range
            for i in range(len(product_names)):
                print(f"{i+1}. {product_names[i]} – {product_prices[i]:.2f}")

    # 3️⃣ Update a product’s price
    elif choice == "3":
        if len(product_names) == 0:
            print("Add items first!")
            continue

        item = input("Enter item name to update price: ").strip()
        if item not in product_names:
            print("Item not found!")
        else:
            index = product_names.index(item)   # Using index() method
            try:
                new_price = float(input("Enter new price: "))
                if new_price <= 0:
                    print("Price cannot be less than or equal to 0!")
                    continue
                product_prices[index] = new_price
                print(f"Price of '{item}' updated to {new_price:.2f}")
            except ValueError:
                print("Invalid price!")

    # 4️⃣ Search for a product
    elif choice == "4":
        if len(product_names) == 0:
            print("Add items first!")
            continue

        item = input("Enter item name to search: ").strip()
        # Using for-each loop
        found = False
        for i, name in enumerate(product_names):
            if name.lower() == item.lower():
                print(f"{name} – {product_prices[i]:.2f}")
                found = True
                break
        if not found:
            print("Product not found!")

    # 5️⃣ Exit the program
    elif choice == "5":
        print("Exiting program. Goodbye!")
        break

    # Invalid menu choice
    else:
        print("Invalid choice. Please try again.")
