# Contact Manager

A Python program that allows users to add, view, search, update, and delete contacts through a terminal-based menu system.

---

## Description

This program acts as a simple contact management system that stores user information inside nested Python dictionaries. Users can create contacts with a phone number, email address, and home address, then manage those contacts through a looping terminal menu.

The program includes features for:

- Adding new contacts
- Viewing all saved contacts
- Searching for a specific contact
- Updating existing contact information
- Deleting contacts from the system

This project was created while learning Python dictionaries, nested dictionaries, functions, loops, conditionals, and user input handling.

---

## How It Works

1. The program starts by creating an empty contact dictionary.
2. A looping menu system continuously asks the user what action they want to perform.
3. When adding a contact, the user enters a name, phone number, email, and address.
4. The contact information is stored inside a nested dictionary.
5. Users can search for contacts by entering a name.
6. Existing contacts can be updated with new information.
7. Contacts can also be permanently deleted from the dictionary.
8. The program continues running until the user chooses the exit option.

---

## Example

```python
Contacts = {
    "John": {
        "Phone Number": "555-1234",
        "Email Address": "john@gmail.com",
        "Home Address": "123 Main Street"
    }
}
```
---

## Concepts Used

- Python dictionaries
- Nested dictionaries
- Functions
- While loops
- Conditionals (`if`, `elif`, `else`)
- User input handling
- Dictionary updating and deletion
- Iterating through dictionaries
- Terminal-based menu systems

---

## File Structure

```
Contact-Manager/
│
├── contact_manager.py
└── README.md
```
---

## Future Improvements

- Save contacts to a file for permanent storage
- Add contact birthday support
- Prevent duplicate contact names
- Search contacts by phone number or email
- Add contact categories or favorites
- Improve formatting and terminal UI

## Author 

Chase Garner