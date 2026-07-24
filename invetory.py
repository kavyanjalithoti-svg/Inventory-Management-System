inventory = []

while True:
    print("\n===== INVENTORY MANAGEMENT SYSTEM =====")
    print("1. Add Product")
    print("2. View Products")
    print("3. Search Product")
    print("4. Update Product")
    print("5. Delete Product")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        product_id = input("Enter Product ID: ")
        product_name = input("Enter Product Name: ")
        quantity = int(input("Enter Quantity: "))
        price = float(input("Enter Price: "))

        product = {
            "id": product_id,
            "name": product_name,
            "quantity": quantity,
            "price": price
        }

        inventory.append(product)
        print("Product added successfully!")

    elif choice == "2":
        if len(inventory) == 0:
            print("No products available.")
        else:
            print("\n----- Product List -----")
            for product in inventory:
                print("ID       :", product["id"])
                print("Name     :", product["name"])
                print("Quantity :", product["quantity"])
                print("Price    :", product["price"])
                print("------------------------")

    elif choice == "3":
        product_id = input("Enter Product ID to search: ")
        found = False

        for product in inventory:
            if product["id"] == product_id:
                print("Product Found")
                print("ID       :", product["id"])
                print("Name     :", product["name"])
                print("Quantity :", product["quantity"])
                print("Price    :", product["price"])
                found = True
                break

        if not found:
            print("Product not found.")

    elif choice == "4":
        product_id = input("Enter Product ID to update: ")

        for product in inventory:
            if product["id"] == product_id:
                product["name"] = input("Enter New Product Name: ")
                product["quantity"] = int(input("Enter New Quantity: "))
                product["price"] = float(input("Enter New Price: "))
                print("Product updated successfully!")
                break
        else:
            print("Product not found.")

    elif choice == "5":
        product_id = input("Enter Product ID to delete: ")

        for product in inventory:
            if product["id"] == product_id:
                inventory.remove(product)
                print("Product deleted successfully!")
                break
        else:
            print("Product not found.")

    elif choice == "6":
        print("Thank you!")
        break

    else:
        print("Invalid choice. Please try again.")