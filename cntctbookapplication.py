contacts = {}

def add_contact():
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")
    address = input("Enter Address: ")

    contacts[name] = {
        "Phone": phone,
        "Email": email,
        "Address": address
    }

    print("Contact added successfully!\n")


def view_contacts():
    if not contacts:
        print("No contacts found.\n")
        return

    print("\nContact List")
    print("-" * 30)
    for name, details in contacts.items():
        print(f"Name: {name} | Phone: {details['Phone']}")
    print()


def search_contact():
    search = input("Enter Name or Phone Number to search: ")

    found = False
    for name, details in contacts.items():
        if search.lower() == name.lower() or search == details["Phone"]:
            print("\nContact Found:")
            print(f"Name: {name}")
            print(f"Phone: {details['Phone']}")
            print(f"Email: {details['Email']}")
            print(f"Address: {details['Address']}\n")
            found = True

    if not found:
        print("Contact not found.\n")


def update_contact():
    name = input("Enter Contact Name to Update: ")

    if name in contacts:
        contacts[name]["Phone"] = input("Enter New Phone Number: ")
        contacts[name]["Email"] = input("Enter New Email: ")
        contacts[name]["Address"] = input("Enter New Address: ")

        print("Contact updated successfully!\n")
    else:
        print("Contact not found.\n")


def delete_contact():
    name = input("Enter Contact Name to Delete: ")

    if name in contacts:
        del contacts[name]
        print("Contact deleted successfully!\n")
    else:
        print("Contact not found.\n")


while True:
    print("===== CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        view_contacts()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        update_contact()
    elif choice == "5":
        delete_contact()
    elif choice == "6":
        print("Thank you for using Contact Book!")
        break
    else:
        print("Invalid choice! Please try again.\n")