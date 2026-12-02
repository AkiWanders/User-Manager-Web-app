from database import UserDatabase
from validators import is_valid_email, is_valid_id, is_valid_name, is_valid_phone

MAX_ATTEMPTS = 5

db = UserDatabase("users.db")


def get_valid_userdata(prompt, validation, error):
    for att in range(MAX_ATTEMPTS):
        value = input(prompt).strip()
        if validation(value):
            return value
        print(error)
    print("Too many invalid attempts. Returning to the menu.")
    return None


def insert_user(user_id, name, phone_number, email):
    if db.insert_user(user_id, name, phone_number, email):
        print("User created successfully!")
    else:
        print("User ID already exists.")


def view_all_users():
    rows = db.get_all_users()

    if not rows:
        print("No users found.")
        return

    for _id, name, phone_number, email in rows:
        print("-" * 30)
        print(f"Id: {_id}")
        print(f"name: {name}")
        print(f"phone number: {phone_number}")
        print(f"email: {email}")


def update_user(user_id):
    if db.get_user(user_id) is None:
        print("User not found.")
        return

    name = get_valid_userdata("Enter new name: ", is_valid_name, "please enter a valid name.")
    if name is None:
        return

    phone_number = get_valid_userdata(
        "Enter new phone number: ", is_valid_phone, "please enter a valid phone number."
    )
    if phone_number is None:
        return

    email = get_valid_userdata("Enter new email: ", is_valid_email, "please enter a valid email.")
    if email is None:
        return

    db.update_user(user_id, name, phone_number, email)
    print("User updated successfully!")


def delete_user(user_id):
    if db.get_user(user_id) is None:
        print("User not found.")
        return

    confirm = input(f"Are you sure you want to delete user {user_id}? (y/n): ")
    if confirm.lower() != "y":
        print("Delete cancelled.")
        return

    db.delete_user(user_id)
    print("Deleted")


def print_menu():
    print("\n" + "=" * 30)
    print("      USER MANAGEMENT SYSTEM")
    print("=" * 30)
    print("1. Create New User")
    print("2. View All Users")
    print("3. Update Existing User")
    print("4. Delete User")
    print("5. Exit Program")
    print("=" * 30)


# Main program
try:
    while True:
        print_menu()
        user_choice = input("Enter your choice (1-5): ").strip()

        if user_choice == "1":
            user_id = get_valid_userdata(
                "enter ID: ", is_valid_id, "please enter a valid number."
            )
            if user_id is None:
                continue

            name = get_valid_userdata(
                "enter Name: ", is_valid_name, "please enter a valid name."
            )
            if name is None:
                continue

            phone_number = get_valid_userdata(
                "enter phone number: ", is_valid_phone, "please enter a valid phone number."
            )
            if phone_number is None:
                continue

            email = get_valid_userdata(
                "enter email: ", is_valid_email, "please enter a valid email."
            )
            if email is None:
                continue

            insert_user(user_id, name, phone_number, email)

        elif user_choice == "2":
            view_all_users()

        elif user_choice == "3":
            user_id = input("Enter user ID to update: ").strip()
            update_user(user_id)

        elif user_choice == "4":
            user_id = input("Enter user ID to delete: ").strip()
            delete_user(user_id)

        elif user_choice == "5":
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 5.")
except (KeyboardInterrupt, EOFError):
    print("Exiting program. Goodbye!")
finally:
    db.close()
