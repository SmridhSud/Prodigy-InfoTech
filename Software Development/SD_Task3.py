import json

# File to store contacts
CONTACTS_FILE = "contacts.json"

# Load contacts from file if available
def load_contacts():
    try:
        with open(CONTACTS_FILE, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []

# Save contacts to file
def save_contacts(contacts):
    with open(CONTACTS_FILE, 'w') as file:
        json.dump(contacts, file, indent=4)

# Display all contacts
def view_contacts(contacts):
    if not contacts:
        print("No contacts found.")
        return
    for i, contact in enumerate(contacts):
        print(f"{i+1}. Name: {contact['name']}, Phone: {contact['phone']}, Email: {contact['email']}")

# Add a new contact
def add_contact(contacts):
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email address: ")
    contacts.append({'name': name, 'phone': phone, 'email': email})
    print("Contact added successfully!")

# Edit an existing contact
def edit_contact(contacts):
    view_contacts(contacts)
    index = int(input("Enter the contact number to edit: ")) - 1
    if 0 <= index < len(contacts):
        name = input(f"Enter new name (leave blank to keep '{contacts[index]['name']}'): ")
        phone = input(f"Enter new phone (leave blank to keep '{contacts[index]['phone']}'): ")
        email = input(f"Enter new email (leave blank to keep '{contacts[index]['email']}'): ")
        
        if name:
            contacts[index]['name'] = name
        if phone:
            contacts[index]['phone'] = phone
        if email:
            contacts[index]['email'] = email
        
        print("Contact updated successfully!")
    else:
        print("Invalid contact number.")

# Delete a contact
def delete_contact(contacts):
    view_contacts(contacts)
    index = int(input("Enter the contact number to delete: ")) - 1
    if 0 <= index < len(contacts):
        contacts.pop(index)
        print("Contact deleted successfully!")
    else:
        print("Invalid contact number.")

def main():
    contacts = load_contacts()

    while True:
        print("\nContact Management System")
        print("1. View Contacts")
        print("2. Add Contact")
        print("3. Edit Contact")
        print("4. Delete Contact")
        print("5. Exit")
        choice = input("Choose an option: ")

        if choice == '1':
            view_contacts(contacts)
        elif choice == '2':
            add_contact(contacts)
        elif choice == '3':
            edit_contact(contacts)
        elif choice == '4':
            delete_contact(contacts)
        elif choice == '5':
            save_contacts(contacts)
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid option, please try again.")

if __name__ == "__main__":
    main()