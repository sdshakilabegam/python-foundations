import json

FILE_NAME = "contacts.json"


def load_contacts():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        return {}


def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)


def find_name(contacts, name):
    for stored_name in contacts:
        if stored_name.lower() == name.lower():
            return stored_name
    return None


def add_contact(contacts):
    name = input("Enter name: ").strip()
    if name == "":
        print("Name cannot be empty.")
        return
    if find_name(contacts, name) is not None:
        print("This contact already exists.")
        return
    phone = input("Enter phone: ").strip()
    email = input("Enter email: ").strip()
    contacts[name] = {"phone": phone, "email": email}
    save_contacts(contacts)
    print("Contact added successfully.")


def view_contacts(contacts):
    if len(contacts) == 0:
        print("No contacts saved yet.")
        return
    print("--- All Contacts ---")
    count = 1
    for name in contacts:
        info = contacts[name]
        print(str(count) + ". " + name + " | " + info["phone"] + " | " + info["email"])
        count = count + 1


def search_contact(contacts):
    keyword = input("Enter name to search: ").strip().lower()
    found = False
    for name in contacts:
        if keyword in name.lower():
            info = contacts[name]
            print("Found: " + name + " | " + info["phone"] + " | " + info["email"])
            found = True
    if not found:
        print("No contact found.")


def delete_contact(contacts):
    name = input("Enter name to delete: ").strip()
    stored_name = find_name(contacts, name)
    if stored_name is None:
        print("Contact not found.")
    else:
        del contacts[stored_name]
        save_contacts(contacts)
        print("Contact deleted successfully.")


def main():
    contacts = load_contacts()
    while True:
        print("")
        print("===== Contact Book =====")
        print("1. Add contact")
        print("2. View all contacts")
        print("3. Search contact")
        print("4. Delete contact")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


main()