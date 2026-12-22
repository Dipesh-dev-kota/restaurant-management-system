import os
import uuid
import datetime as dt

# Delicious Restaurant Management System
# Reconstructed from the submitted CT108 Python Programming assignment report.

MAX_LOGIN_ATTEMPTS = 3
DATE_FORMAT = "%Y-%m-%d"

ROLES = {
    "1": "Admin",
    "2": "Manager",
    "3": "Chef",
    "4": "Customer"
}

USERS_FILE = "users.txt"
MENU_FILE = "menu.txt"
ORDERS_FILE = "orders.txt"
FEEDBACK_FILE = "feedback.txt"
INGREDIENTS_FILE = "ingredients.txt"


# -------------------- File setup and data functions --------------------

def initialize_files():
    files = [USERS_FILE, MENU_FILE, ORDERS_FILE, FEEDBACK_FILE, INGREDIENTS_FILE]

    for filename in files:
        if not os.path.exists(filename):
            with open(filename, "w", encoding="utf-8") as file:
                pass

    if not load_users():
        save_user("admin", "admin123", "Admin")


def save_user(username, password, role):
    with open(USERS_FILE, "a", encoding="utf-8") as file:
        file.write(f"{username}:{password}:{role}\n")


def load_users():
    users = []
    try:
        with open(USERS_FILE, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split(":")
                if len(parts) == 3:
                    username, password, role = parts
                    users.append({
                        "username": username,
                        "password": password,
                        "role": role
                    })
    except FileNotFoundError:
        return []
    return users


def save_menu_item(item_id, name, category, price):
    with open(MENU_FILE, "a", encoding="utf-8") as file:
        file.write(f"{item_id}:{name}:{category}:{price:.2f}\n")


def load_menu():
    menu = []
    try:
        with open(MENU_FILE, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split(":")
                if len(parts) == 4:
                    item_id, name, category, price = parts
                    try:
                        menu.append({
                            "id": item_id,
                            "name": name,
                            "category": category,
                            "price": float(price)
                        })
                    except ValueError:
                        continue
    except FileNotFoundError:
        return []
    return menu


def save_order(order_id, username, item_id, quantity, status):
    today = dt.date.today().strftime(DATE_FORMAT)
    with open(ORDERS_FILE, "a", encoding="utf-8") as file:
        file.write(f"{order_id}:{username}:{item_id}:{quantity}:{status}:{today}\n")


def load_orders():
    orders = []
    try:
        with open(ORDERS_FILE, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split(":")
                if len(parts) == 6:
                    order_id, username, item_id, quantity, status, date = parts
                    try:
                        orders.append({
                            "order_id": order_id,
                            "username": username,
                            "item_id": item_id,
                            "quantity": int(quantity),
                            "status": status,
                            "date": date
                        })
                    except ValueError:
                        continue
    except FileNotFoundError:
        return []
    return orders


def save_feedback(username, message):
    today = dt.date.today().strftime(DATE_FORMAT)
    message = message.replace(":", ";")
    with open(FEEDBACK_FILE, "a", encoding="utf-8") as file:
        file.write(f"{username}:{message}:{today}\n")


def load_feedback():
    feedback_list = []
    try:
        with open(FEEDBACK_FILE, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split(":")
                if len(parts) == 3:
                    username, message, date = parts
                    feedback_list.append({
                        "username": username,
                        "message": message,
                        "date": date
                    })
    except FileNotFoundError:
        return []
    return feedback_list


def save_ingredient_request(username, ingredient, quantity):
    today = dt.date.today().strftime(DATE_FORMAT)
    ingredient = ingredient.replace(":", ";")
    with open(INGREDIENTS_FILE, "a", encoding="utf-8") as file:
        file.write(f"{username}:{ingredient}:{quantity}:{today}\n")


def load_ingredient_requests():
    requests = []
    try:
        with open(INGREDIENTS_FILE, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split(":")
                if len(parts) == 4:
                    username, ingredient, quantity, date = parts
                    requests.append({
                        "username": username,
                        "ingredient": ingredient,
                        "quantity": quantity,
                        "date": date
                    })
    except FileNotFoundError:
        return []
    return requests


# -------------------- Validation and account functions --------------------

def validate_login(username, password, role):
    for user in load_users():
        if (user["username"] == username and
                user["password"] == password and
                user["role"].lower() == role.lower()):
            return True
    return False


def validate_price(price):
    try:
        price = float(price)
        if price < 0:
            print("Invalid price. Please enter a non-negative amount.")
            return None
        return price
    except ValueError:
        print("Invalid price. Please enter a number.")
        return None


def validate_quantity(quantity):
    try:
        quantity = int(quantity)
        if quantity <= 0:
            print("Invalid quantity. Please enter a positive integer.")
            return None
        return quantity
    except ValueError:
        print("Invalid quantity. Please enter a whole number.")
        return None


def validate_username(username, role):
    for user in load_users():
        if user["username"].lower() == username.lower() and user["role"].lower() == role.lower():
            return False
    return True


def find_user(username, role):
    for user in load_users():
        if user["username"].lower() == username.lower() and user["role"].lower() == role.lower():
            return user
    return None


def update_user_profile(username, role):
    new_password = input("Enter new password: ").strip()
    if not new_password:
        print("Password cannot be empty.")
        return

    users = load_users()
    with open(USERS_FILE, "w", encoding="utf-8") as file:
        for user in users:
            if user["username"] == username and user["role"].lower() == role.lower():
                user["password"] = new_password
            file.write(f'{user["username"]}:{user["password"]}:{user["role"]}\n')
    print("Password updated successfully.")


def delete_user(username, role):
    users = load_users()
    found = False
    with open(USERS_FILE, "w", encoding="utf-8") as file:
        for user in users:
            if user["username"].lower() == username.lower() and user["role"].lower() == role.lower():
                found = True
            else:
                file.write(f'{user["username"]}:{user["password"]}:{user["role"]}\n')
    if found:
        print("User deleted successfully.")
    else:
        print("User not found.")


# -------------------- Menu helper functions --------------------

def display_menu():
    menu = load_menu()
    if not menu:
        print("No menu items are available.")
        return

    print("\n--- Restaurant Menu ---")
    for item in menu:
        print(f'ID: {item["id"]}, Name: {item["name"]}, '
              f'Category: {item["category"]}, Price: RM {item["price"]:.2f}')


def add_menu_item():
    menu = load_menu()
    item_id = f"M{len(menu) + 1:03d}"

    name = input("Enter item name: ").strip()
    category = input("Enter category: ").strip()
    if not name or not category:
        print("Name and category cannot be empty.")
        return

    price = validate_price(input("Enter price: "))
    if price is None:
        return

    save_menu_item(item_id, name, category, price)
    print(f"Menu item added successfully. Item ID: {item_id}")


def edit_menu_item():
    menu = load_menu()
    item_id = input("Enter item ID to edit: ").strip().upper()
    found = False

    for item in menu:
        if item["id"] == item_id:
            found = True
            new_name = input(f'New name [{item["name"]}]: ').strip() or item["name"]
            new_category = input(f'New category [{item["category"]}]: ').strip() or item["category"]
            price_text = input(f'New price [{item["price"]:.2f}]: ').strip()
            new_price = item["price"] if not price_text else validate_price(price_text)
            if new_price is None:
                return
            item["name"] = new_name
            item["category"] = new_category
            item["price"] = new_price
            break

    if not found:
        print("Menu item not found.")
        return

    with open(MENU_FILE, "w", encoding="utf-8") as file:
        for item in menu:
            file.write(f'{item["id"]}:{item["name"]}:{item["category"]}:{item["price"]:.2f}\n')
    print("Menu item updated successfully.")


def delete_menu_item():
    menu = load_menu()
    item_id = input("Enter item ID to delete: ").strip().upper()
    new_menu = [item for item in menu if item["id"] != item_id]

    if len(new_menu) == len(menu):
        print("Menu item not found.")
        return

    with open(MENU_FILE, "w", encoding="utf-8") as file:
        for item in new_menu:
            file.write(f'{item["id"]}:{item["name"]}:{item["category"]}:{item["price"]:.2f}\n')
    print("Menu item deleted successfully.")


# -------------------- Admin module --------------------

def manage_staff():
    print("\n1. Add Staff\n2. Edit Staff Password\n3. Delete Staff")
    choice = input("Choice: ").strip()

    if choice == "1":
        print("1. Manager\n2. Chef")
        role_choice = input("Enter role: ").strip()
        role = {"1": "Manager", "2": "Chef"}.get(role_choice)
        if not role:
            print("Invalid role.")
            return

        username = input("Enter username: ").strip()
        password = input("Enter password: ").strip()
        if not username or not password:
            print("Username and password cannot be empty.")
        elif not validate_username(username, role):
            print("Username already exists for this role.")
        else:
            save_user(username, password, role)
            print(f"{role} added successfully.")

    elif choice == "2":
        role = input("Enter role (Manager/Chef): ").strip().title()
        username = input("Enter username: ").strip()
        if role not in ("Manager", "Chef") or not find_user(username, role):
            print("Staff member not found.")
        else:
            update_user_profile(username, role)

    elif choice == "3":
        role = input("Enter role (Manager/Chef): ").strip().title()
        username = input("Enter username: ").strip()
        if role not in ("Manager", "Chef"):
            print("Invalid role.")
        else:
            delete_user(username, role)
    else:
        print("Invalid choice.")


def view_sales_report():
    month = input("Enter month (YYYY-MM): ").strip()
    menu = {item["id"]: item for item in load_menu()}
    total_orders = 0
    total_sales = 0.0

    for order in load_orders():
        if order["date"].startswith(month) and order["item_id"] in menu:
            total_orders += 1
            total_sales += menu[order["item_id"]]["price"] * order["quantity"]

    print(f"\nSales Report for {month}")
    print(f"Number of orders: {total_orders}")
    print(f"Total sales: RM {total_sales:.2f}")


def admin_menu(username):
    while True:
        print("\n--- Admin Menu ---")
        print("1. Manage Staff")
        print("2. View Sales Report")
        print("3. View Feedback")
        print("4. Update Profile")
        print("5. Logout")
        choice = input("Enter operation number: ").strip()

        if choice == "1":
            manage_staff()
        elif choice == "2":
            view_sales_report()
        elif choice == "3":
            feedback_list = load_feedback()
            if not feedback_list:
                print("No feedback available.")
            for item in feedback_list:
                print(f'{item["date"]} - {item["username"]}: {item["message"]}')
        elif choice == "4":
            update_user_profile(username, "Admin")
        elif choice == "5":
            print("Logging out...")
            return
        else:
            print("Invalid choice.")


# -------------------- Manager module --------------------

def manage_customers():
    print("\n1. Add Customer\n2. Edit Customer Password\n3. Delete Customer")
    choice = input("Choice: ").strip()

    if choice == "1":
        username = input("Enter username: ").strip()
        password = input("Enter password: ").strip()
        if not username or not password:
            print("Username and password cannot be empty.")
        elif not validate_username(username, "Customer"):
            print("Username already exists.")
        else:
            save_user(username, password, "Customer")
            print("Customer added successfully.")

    elif choice == "2":
        username = input("Enter username: ").strip()
        if find_user(username, "Customer"):
            update_user_profile(username, "Customer")
        else:
            print("Customer not found.")

    elif choice == "3":
        username = input("Enter username: ").strip()
        delete_user(username, "Customer")
    else:
        print("Invalid choice.")


def manager_menu(username):
    while True:
        print("\n--- Manager Menu ---")
        print("1. Manage Customer")
        print("2. Manage Menu")
        print("3. View Ingredient Requests")
        print("4. Update Profile")
        print("5. Logout")
        choice = input("Enter operation number: ").strip()

        if choice == "1":
            manage_customers()
        elif choice == "2":
            print("\n1. Add Menu Item\n2. Edit Menu Item\n3. Delete Menu Item")
            sub_choice = input("Choice: ").strip()
            if sub_choice == "1":
                add_menu_item()
            elif sub_choice == "2":
                edit_menu_item()
            elif sub_choice == "3":
                delete_menu_item()
            else:
                print("Invalid choice.")
        elif choice == "3":
            requests = load_ingredient_requests()
            if not requests:
                print("No ingredient requests.")
            for request in requests:
                print(f'{request["date"]} - {request["username"]}: '
                      f'{request["ingredient"]}, quantity: {request["quantity"]}')
        elif choice == "4":
            update_user_profile(username, "Manager")
        elif choice == "5":
            print("Logging out...")
            return
        else:
            print("Invalid choice.")


# -------------------- Chef module --------------------

def update_order_status():
    orders = load_orders()
    order_id = input("Enter order ID: ").strip().upper()
    new_status = input("Enter new status (In Progress/Completed): ").strip().title()

    if new_status not in ("In Progress", "Completed"):
        print("Invalid status.")
        return

    found = False
    for order in orders:
        if order["order_id"] == order_id:
            order["status"] = new_status
            found = True

    if not found:
        print("Order not found.")
        return

    with open(ORDERS_FILE, "w", encoding="utf-8") as file:
        for order in orders:
            file.write(f'{order["order_id"]}:{order["username"]}:{order["item_id"]}:'
                       f'{order["quantity"]}:{order["status"]}:{order["date"]}\n')
    print("Order status updated.")


def chef_menu(username):
    while True:
        print("\n--- Chef Menu ---")
        print("1. View Orders")
        print("2. Update Order Status")
        print("3. Request Ingredients")
        print("4. Update Profile")
        print("5. Logout")
        choice = input("Enter operation number: ").strip()

        if choice == "1":
            orders = load_orders()
            if not orders:
                print("No orders available.")
            for order in orders:
                print(f'{order["order_id"]}: {order["username"]}, '
                      f'{order["item_id"]}, quantity {order["quantity"]}, {order["status"]}')
        elif choice == "2":
            update_order_status()
        elif choice == "3":
            ingredient = input("Enter ingredient name: ").strip()
            quantity = validate_quantity(input("Enter quantity: "))
            if ingredient and quantity is not None:
                save_ingredient_request(username, ingredient, quantity)
                print("Ingredient request saved.")
            elif not ingredient:
                print("Ingredient name cannot be empty.")
        elif choice == "4":
            update_user_profile(username, "Chef")
        elif choice == "5":
            print("Logging out...")
            return
        else:
            print("Invalid choice.")


# -------------------- Customer module --------------------

def place_order(username):
    menu = load_menu()
    if not menu:
        print("The menu is currently empty.")
        return

    display_menu()
    item_id = input("Enter item ID: ").strip().upper()
    selected_item = None

    for item in menu:
        if item["id"] == item_id:
            selected_item = item
            break

    if selected_item is None:
        print("Menu item not found.")
        return

    quantity = validate_quantity(input("Enter quantity: "))
    if quantity is None:
        return

    order_id = "ORD" + uuid.uuid4().hex[:6].upper()
    save_order(order_id, username, item_id, quantity, "Pending")
    total = selected_item["price"] * quantity
    print(f"Order placed successfully. Order ID: {order_id}")
    print(f"Total: RM {total:.2f}")
    print("Payment confirmed (simulated).")


def view_customer_orders(username):
    orders = [order for order in load_orders() if order["username"] == username]
    if not orders:
        print("You have no orders.")
        return

    for order in orders:
        print(f'{order["order_id"]} | Item: {order["item_id"]} | '
              f'Quantity: {order["quantity"]} | Status: {order["status"]} | Date: {order["date"]}')


def customer_menu(username):
    while True:
        print("\n--- Customer Menu ---")
        print("1. View & Order Food")
        print("2. View Order Status")
        print("3. Send Feedback")
        print("4. Update Profile")
        print("5. Logout")
        choice = input("Enter operation number: ").strip()

        if choice == "1":
            place_order(username)
        elif choice == "2":
            view_customer_orders(username)
        elif choice == "3":
            message = input("Enter your feedback: ").strip()
            if message:
                save_feedback(username, message)
                print("Feedback submitted successfully.")
            else:
                print("Feedback cannot be empty.")
        elif choice == "4":
            update_user_profile(username, "Customer")
        elif choice == "5":
            print("Logging out...")
            return
        else:
            print("Invalid choice.")


# -------------------- Main program and login --------------------

def main():
    initialize_files()

    while True:
        print("\n===================================")
        print("     DELICIOUS RESTAURANT SYSTEM")
        print("===================================")
        print("1. Admin")
        print("2. Manager")
        print("3. Chef")
        print("4. Customer")
        print("5. Exit")

        role_choice = input("Enter role: ").strip()
        if role_choice == "5":
            print("Thank you for using Delicious Restaurant System.")
            break

        role = ROLES.get(role_choice)
        if role is None:
            print("Invalid role. Please choose 1 to 5.")
            continue

        username = input("Enter username: ").strip()
        password = input("Enter password: ").strip()

        attempts = 0
        logged_in = False

        while attempts < MAX_LOGIN_ATTEMPTS:
            if validate_login(username, password, role):
                print(f"Welcome, {username}!")
                logged_in = True
                break

            attempts += 1
            remaining = MAX_LOGIN_ATTEMPTS - attempts
            if remaining == 0:
                print("Maximum login attempts reached.")
            else:
                print(f"Invalid credentials. {remaining} attempt(s) remaining.")
                username = input("Enter username: ").strip()
                password = input("Enter password: ").strip()

        if logged_in:
            if role == "Admin":
                admin_menu(username)
            elif role == "Manager":
                manager_menu(username)
            elif role == "Chef":
                chef_menu(username)
            elif role == "Customer":
                customer_menu(username)


if __name__ == "__main__":
    main()
