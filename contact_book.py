import json
print("---Contact Book---")
contacts = []
try:
    with open("contacts.json", "r") as f:
        contacts = json.load(f)
except:
    contacts = []
def save_contacts():
    with open("contacts.json", "w") as f:
        json.dump(contacts, f, indent=4)
def contact():
    print("Menu")
    print("1.Create a contact.")
    print("2.View contact list.")
    print("3.Search a contact.")
    print("4.Update a contact.")
    print("5.Delete a contact.")
    print("6.Exit.")
while True:
    contact()
    option = int(input("Enter the option: "))
    if option == 1:
        print("---Creating a contact---")
        n = input("Enter name: ")
        ph = input("Enter mobile number: ")
        e_id = input("Enter email_id: ")
        add = input("Enter address: ")
        con = { "Name" : n, "Phno" : ph, "Email": e_id, "Address" : add }
        contacts.append(con)
        print("Contact created.")
        save_contacts()
        print()
    
    elif option == 2:
        print("---List of contacts---")
        if len(contacts) == 0:
            print("No contacts found.")
        else:
           for index, i in enumerate(contacts, start = 1):
               print(index, ".", i["Name"], "-", i["Phno"])
        print()
    
    elif option == 3:
        print("---Searching a contact---")
        search = input("Enter the name or phno: ")
        found = False
        for i in contacts:
            if i["Name"].lower() == search.lower() or i["Phno"] == search:
                found = True
                print(i)
                break
        if not found:
            print("Contact not found.")
        print()

    elif option == 4:
        print("---Updating contact---")
        update = input("Enter the name of a person to update: ")
        found = False
        for i in contacts:
            if i["Name"].lower() == update.lower():
                modify = input("Enter the field to update(Name / Phno / Email / Address): ")
                new = input("Enter modified value: ")
                if modify in ["Name", "Phno", "Email", "Address" ]:
                    i[modify] = new
                    found = True
                    print("Contact updated.")
                    save_contacts()
                    print()
                    break
                else:
                    print("Invalid field.")
        if not found:
            print("Contact not found.")
        else:
            print("Modified contact:")
            for i in contacts:
                print(i)
    
    
    elif option == 5:
        print("---Removing the contact---")
        rem = input("Enter the name of a contact to delete: ")  
        found = False
        for i in contacts:
            if i["Name"].lower() == rem.lower():
                contacts.remove(i)
                found = True
                save_contacts()
                print("Contact removed.")
                print()
                break
        if not found:
            print("Contact not found.")
        else:
            for index, i in enumerate(contacts, start = 1):
                print(index, ".", i)
            
    elif option == 6:
        print("---EXIT---")
        break

    else:
        print("Enter valid option.")