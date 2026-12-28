import json
import os

FILE_NAME = "contacts.json"


# Load contacts from file
def load_contacts():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []
    return []


# Save contacts to file
def save_contacts():
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)


# Add new contact
def add_contact():
    print("\n===== ADD CONTACT =====")

    name = input("Enter Name: ").strip()
    phone = input("Enter Phone Number: ").strip()
    email = input("Enter Email Address: ").strip()

    if not name or not phone or not email:
        print("All fields are required!")
        return

    if not phone.isdigit() or len(phone) != 10:
        print("Please enter a valid 10-digit phone number!")
        return

    if "@" not in email or "." not in email:
        print("Please enter a valid email address!")
        return

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(contact)
    save_contacts()

    print("Contact added successfully!")


# View all contacts
def view_contacts():
    print("\n===== CONTACT LIST =====")

    if not contacts:
        print("No contacts found!")
        return

    for index, contact in enumerate(contacts, start=1):
        print("\nContact Number:", index)
        print("Name:", contact["name"])
        print("Phone:", contact["phone"])
        print("Email:", contact["email"])


# Edit existing contact
def edit_contact():
    view_contacts()

    if not contacts:
        return

    try:
        number = int(input("\nEnter contact number to edit: "))

        if 1 <= number <= len(contacts):
            contact = contacts[number - 1]

            print("Press Enter to keep the existing value.")

            name = input("Enter New Name: ").strip()
            phone = input("Enter New Phone Number: ").strip()
            email = input("Enter New Email Address: ").strip()

            if name:
                contact["name"] = name

            if phone:
                if not phone.isdigit() or len(phone) != 10:
                    print("Invalid phone number! Changes not saved.")
                    return
                contact["phone"] = phone

            if email:
                if "@" not in email or "." not in email:
                    print("Invalid email address! Changes not saved.")
                    return
                contact["email"] = email

            save_contacts()
            print("Contact updated successfully!")

        else:
            print("Invalid contact number!")

    except ValueError:
        print("Please enter a valid number!")


# Delete contact
def delete_contact():
    view_contacts()

    if not contacts:
        return

    try:
        number = int(input("\nEnter contact number to delete: "))

        if 1 <= number <= len(contacts):
            deleted_contact = contacts.pop(number - 1)
            save_contacts()

            print(deleted_contact["name"], "deleted successfully!")

        else:
            print("Invalid contact number!")

    except ValueError:
        print("Please enter a valid number!")


# Main program
contacts = load_contacts()

while True:
    print("\n===== CONTACT MANAGEMENT SYSTEM =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Edit Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("\nEnter your choice (1-5): ")

    if choice == "1":
        add_contact()

    elif choice == "2":
        view_contacts()

    elif choice == "3":
        edit_contact()

    elif choice == "4":
        delete_contact()

    elif choice == "5":
        print("Thank you for using Contact Management System!")
        break

    else:
        print("Invalid choice! Please select 1 to 5.")
