contact_dictionary = {}

def add_contact():
    name = input("Enter name: ")
    phonenum = input("Enter phone number: ")
    emailaddress = input("Enter email: ")
    homeaddress = input("Enter address: ")


    contact_dictionary[name] =  {
        "Phone Number": phonenum,
        "Email": emailaddress,
        "Address": homeaddress
    }

def view_contacts():
    print(contact_dictionary)

def search_contact(): 
    searchbyname = input("Enter name: ")
    if searchbyname in contact_dictionary:
        print(contact_dictionary[searchbyname])

def update_contact():
    updatecontact = input("Which contact would you like to update?: ")
    print(contact_dictionary[updatecontact])
    
    newphonenum = input("Enter updated phone number: ")
    newemailaddress = input("Enter updated email: ")
    newhomeaddress = input("Enter updated address: ")

    contact_dictionary[updatecontact] = {
        "Phone Number": newphonenum,
        "Email": newemailaddress,
        "Address": newhomeaddress
    }

def delete_contact():
    delcontact = input("Which contact would you like to delete?: ")
    del contact_dictionary[delcontact]


running = True 

while running:
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Choose: ")
    if choice == "1":
        print("Add Contact")
        add_contact()
        print("\n")
    elif choice == "2":
        print("View Contact")
        view_contacts()
        print("\n")
    elif choice == "3":
        print("Search Contact")
        search_contact()
        print("\n")
    elif choice == "4":
        print("Update Contact")
        update_contact()
        print("\n")
    elif choice == "5":
        print("Delete Contact")
        delete_contact()
        print("\n")
    else:
        running = False