import json
import os

FILE_NAME = "contacts.json"

def load_contacts():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)
        
def add_contact(contacts):
    name = input("Enter name: ").strip()
    phone = input("Enter phone number: ").strip()
    email = input("Enter email: ").strip()
    
    if not name or not phone:
        print("Name and phone are required!\n")
        return
    
    contact = {
        "id": len(contacts) + 1,
        "name": name,
        "phone": phone,
        "email": email
    }
    contacts.append(contact)
    save_contacts(contacts)
    print("Contact added Successfully!\n")
    
def view_contacts(contacts):
    if not contacts:
        print("No contacts Found.\n")
        return
    
    print("\n Contact List: ")
    print("-" * 50)
    for contact in contacts:
        print(f"ID: {contact['id']}")
        print(f"Name: {contact['name']}")
        print(f"Phone: {contact['phone']}")
        print(f"Email: {contact['email']}")
        print("-" * 50)
    print()
    
def Search_contact(contacts):
    keyword = input("Enter name to search: ").lower()
    results = [c for c in contacts if keyword in c["name"].lower()]
    if results:
        print("\n Search Results:")
        for c in results:
            print(f"{c['id']} - {c['name']} ({c['phone']})")
        print()
    else:
        print("No matching contacts found.\n")
        
def delete_contact(contacts):
    try:
        contact_id = int(input("Enter contact ID to delete: "))
    except ValueError:
        print("Invalid ID.\n")
        return
    
    for contact in contacts:
        if contact["id"] == contact_id:
            contacts.remove(contact)
            save_contacts(contacts)
            print("Contact deleted!\n")
            return
    print("Contact not Found.\n")
    
def update_contact(contacts):
    try:
        contact_id = int(input("Enter contact ID to update: "))
    except ValueError:
        print("Invalid ID.\n")
        return
    
    for contact in contacts:
        if contact["id"] == contact_id:
            print("Leave blank to keep old value")
            
            new_name = input(f"New name({contact['name']}): ").strip()
            new_phone = input(f"New phone ({contact['phone']}): ").strip()
            new_email = input(f"New email ({contact['email']}): ").strip()
            
            if new_name:
                contact["name"] = new_name
            if new_phone:
                contact["phone"] = new_phone
            if new_email:
                contact["email"] = new_email
                
            save_contacts(contacts)
            print("Contact updated successfully!\n")
            return
    print("Contact not Found.\n")
    

def menu():
    contacts = load_contacts()
    
    while True:
        print("=== Contact Book ===")
        print("1. Add contact")
        print("2. View contact")
        print("3. Search contact")
        print("4. Update Contact")
        print("5. Delete contact")
        print("6. Exit")
        
        choice = input("Enter choice: ")
        
        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            Search_contact(contacts)
        elif choice == "4":
            update_contact(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "6":
            print("GoodBye!!")
            break
        else:
            print("Invalid choice!\n")
            
            
menu()
    