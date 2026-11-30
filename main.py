import getpass
import json


def load_accounts():
    try:
        with open("accounts.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def add_account():
    website = input("Enter website: ").strip().lower()
    username = input("Enter username: ").strip()
    password = getpass.getpass("Enter password: ")

    account = {
        "website": website,
        "username": username,
        "password": password
    }

    accounts.append(account)
    save_account()
    print("Account added successfully!")


def view_accounts():
    if not accounts:
        print("No account found!")
        return

    for account in accounts:
        print("--------------------")
        print("Website:", account["website"])
        print("Username:", account["username"])
        print("Password:", account["password"])


def save_account():
    with open("accounts.json", "w") as file:
        json.dump(accounts, file, indent=4)


accounts = load_accounts()

def search_account():
    search = input("Enter website to search: ").strip().lower()
    for account in accounts:
        if account["website"]==search:
            print("Website: ",account["website"])
            print("Username: ",account["username"])
            return
    print("Account not found!")
    return

def update_account():
    website = input("Enter website: ").strip().lower()

    for account in accounts:
        if account["website"] == website:
            new_username = input("Enter new username: ").strip()

            account["username"]=new_username

            save_account()
            print("Username updated!")
            return

    print("Account not found!")

def delete_account():
    website = input("Enter website to delete: ").strip().lower()

    for account in accounts:
        if account["website"] == website:
            accounts.remove(account)
            save_account()
            print("Account deleted successfully!")
            return

    print("Account not found!")


while True:
    print("\n===== PASSWORD MANAGER =====")
    print("1. Add Account")
    print("2. View Accounts")
    print("3. Search Account")
    print("4. Update Account")
    print("5. Delete Account")
    print("6. Exit")

    choice = input("Choose an option: ").strip()

    if choice == "1":
        add_account()
    elif choice == "2":
        view_accounts()
    elif choice == "3":
        search_account()
    elif choice == "4":
        update_account()
    elif choice == "5":
        delete_account()
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")