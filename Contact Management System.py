contacts = {}

def add_contact():
    name = input("Name: ")
    phone = input("Phone: ")
    contacts[name] = phone

def view_contacts():
    for name, phone in contacts.items():
        print(name, ":", phone)

def delete_contact():
    name = input("Enter name to delete: ")
    contacts.pop(name, "Not found")

while True:
    print("\n1.Add  2.View  3.Delete  4.Exit")
    choice = input("Choose: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        view_contacts()
    elif choice == "3":
        delete_contact()
    elif choice == "4":
        break
