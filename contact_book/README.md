# Contact Book

A menu-driven Python program to manage contacts. It uses functions and stores the contacts in a JSON file.

## Features

- Add a contact (name, phone, email)
- View all contacts
- Search a contact by name (partial match)
- Delete a contact
- Contacts are saved in `contacts.json`, so they stay after the program closes

## Setup steps

1. Install Python 3 (check with `python3 --version`).
2. Clone the repository:
   `git clone https://github.com/sdshakilabegam/python-foundations.git`
3. Go into the project folder:
   `cd python-foundations/contact_book`
4. Run the program:
   `python3 contact_book.py`

No extra libraries are needed. The program uses only the built-in `json` module.

## Files

- `contact_book.py` - the main program
- `contacts.json` - created automatically when the first contact is added

## How it works

- `load_contacts()` reads the JSON file (an empty book if the file is missing).
- `save_contacts()` writes the contacts to the JSON file.
- `add_contact()`, `view_contacts()`, `search_contact()` and `delete_contact()` handle each menu option.
- `main()` shows the menu in a loop until the user chooses Exit.

## Sample output

```
===== Contact Book =====
1. Add contact
2. View all contacts
3. Search contact
4. Delete contact
5. Exit
Enter your choice (1-5): 1
Enter name: Ammu
Enter phone: 9876543210
Enter email: ammu@example.com
Contact added successfully.

Enter your choice (1-5): 2
--- All Contacts ---
1. Ammu | 9876543210 | ammu@example.com
2. Rahman | 9123456780 | rahman@example.com

Enter your choice (1-5): 3
Enter name to search: am
Found: Ammu | 9876543210 | ammu@example.com

Enter your choice (1-5): 4
Enter name to delete: Ammu
Contact deleted successfully.

Enter your choice (1-5): 9
Invalid choice. Please enter a number from 1 to 5.

Enter your choice (1-5): 5
Goodbye!
```

## Sample contacts.json

```
{
    "Rahman": {
        "phone": "9123456780",
        "email": "rahman@example.com"
    }
}
```

## Concepts used

Functions, dictionaries, loops, if/elif/else, string methods, file handling, JSON and try/except.
