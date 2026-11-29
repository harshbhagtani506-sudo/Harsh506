import os
from datetime import datetime

FILE_NAME = "journal.txt"

def add_entry():
    entry = input("Enter your journal entry: ")

    with open(FILE_NAME, "a") as file:
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"[{date}]\n{entry}\n\n")

    print("Entry added successfully!")


def view_entries():
    try:
        with open(FILE_NAME, "r") as file:
            data = file.read()

            if data:
                print("\nYour Journal Entries:")
                print("-----------------------------")
                print(data)
            else:
                print("No journal entries found.")

    except FileNotFoundError:
        print("Error: The journal file does not exist.")
        print("Please add a new entry first.")


def search_entry():
    keyword = input("Enter a keyword or date to search: ")

    try:
        with open(FILE_NAME, "r") as file:
            data = file.read()

        if keyword.lower() in data.lower():
            print("\nMatching Entries:")
            print(data)
        else:
            print("No entries were found for the keyword:", keyword)

    except FileNotFoundError:
        print("Journal file does not exist.")


def delete_entries():
    if not os.path.exists(FILE_NAME):
        print("No journal entries to delete.")
        return

    confirm = input("Are you sure you want to delete all entries? (yes/no): ")

    if confirm.lower() == "yes":
        os.remove(FILE_NAME)
        print("All journal entries have been deleted.")
    else:
        print("Delete operation cancelled.")


# Main Menu
while True:
    print("\n===== Personal Journal Manager =====")
    print("1. Add a New Entry")
    print("2. View All Entries")
    print("3. Search for an Entry")
    print("4. Delete All Entries")
    print("5. Exit")

    choice = input("Please select an option: ")

    if choice == "1":
        add_entry()

    elif choice == "2":
        view_entries()

    elif choice == "3":
        search_entry()

    elif choice == "4":
        delete_entries()

    elif choice == "5":
        print("Thank you for using Personal Journal Manager. Goodbye!")
        break

    else:
        print("Invalid option. Please select a valid option.")
