'''
contact manager app
A beginer-friendly project demonstrating
-Variables , user input , typecasting
-Lists and dictionaries
-Functions and f-strings
'''

contacts=[]

#add a contact
def add_contact():
    '''Adds a new contact to the contacts list.'''
    name=input("Enter contact name:")
    phone=input("Enter contact phone number:")
    email=input("Enter contact email:")
    contact_info={"name":name,"phone":phone,"email":email}
    contacts.append(contact_info)
    print(f"Contact '{name}' has been added to the list.\n")


#view all contacts
def view_contacts():
    '''Displays all the contacts in the contacts list.'''
    if not contacts:
        print("No contacts available.\n")
    else:
        print("Contacts in the list:")
        for index, contact in enumerate(contacts, start=1):
            print(f"{index}. Name: {contact['name']}, Phone: {contact['phone']}, Email: {contact['email']}")
        
#search contact
def search_contact(name):
    '''Searches for a contact by name and displays the contact information if found.'''
    for contact in contacts:
        if contact['name'].lower() == name.lower():
            print(f"Contact found: Name: {contact['name']}, Phone: {contact['phone']}, Email: {contact['email']}")
            return
    print(f"No contact found with the name '{name}'.\n")
#delete contact
def delete_contact(name):
    '''Deletes a contact by name if found.'''
    global contacts
    contacts = [contact for contact in contacts if contact['name'].lower() != name.lower()]
    print(f"Contact '{name}' has been deleted from the list.\n")

while True:
        print("""
                Contact Manager App
                    1) Add Contact
                    2) View Contacts
                    3) Search Contact
                    4) Delete Contact
                    5) Exit
                """)
        choice=int(input("Enter your choice (1-5):"))
        if choice==1:
            add_contact()
        elif choice==2:
            view_contacts()
        elif choice==3:
            name=input("Enter the name of the contact to search:")
            search_contact(name)
        elif choice==4:
            name=input("Enter the name of the contact to delete:")
            delete_contact(name)
        elif choice==5:
            print("Exiting the Contact Manager App. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.\n")