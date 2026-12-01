import getpass
from vault import start_vault,verify_master_password
from generate_password import generate_and_show_password

'''def load_accounts():
    try:
        with open("accounts.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []'''

def add_account():
    website = input("Enter website: ").strip().lower()
    username = input("Enter username: ").strip()
    print("1. Enter password manually")
    print("2. Generate password")
    choice = input("Choose an option: ")
    if choice == "1":
        password = getpass.getpass("Enter password: ")
    elif choice == "2":
        password = generate_and_show_password()
    else:
        print("Choose a valid number!")
        return
    

    account = {
        "website": website,
        "username": username,
        "password": password
    }

    accounts.append(account)
    save_accounts()
    print("Account added successfully!")


def view_accounts():
    if not accounts:
        print("No account found!")
        return

    for account in accounts:
        print("--------------------")
        print("Website:", account["website"])
        print("Username:", account["username"])
        print("Password:","*"*len(account["password"]))


def save_accounts():
    from vault import save_accounts as save_encrypted_accounts
    save_encrypted_accounts(accounts, salt, key)


result = start_vault()

if result is None:
    print("Unable to unlock vault. Exiting.")
    exit()

accounts, salt, key = result

def search_account():
    search = input("Enter website to search: ").strip().lower()
    for account in accounts:
        if account["website"]==search:
            print("Website: ",account["website"])
            print("Username: ",account["username"])
            return
    print("Account not found!")

def reveal_password():
    master_password = getpass.getpass("Confirm master password: ")

    if not verify_master_password(master_password, salt, key):
        print("Incorrect master password!")
        return

    search = input("Enter website to search: ").strip().lower()
    for account in accounts:
        if account["website"]==search:
            print("Website: ",account["website"])
            print("Username: ",account["username"])
            print("Password: ",account["password"])
            return
    print("Account not found!")
    

def confirm_master_password():
    for attempt in range(3):
        password = getpass.getpass("Confirm master password: ")
        if verify_master_password(password, salt, key):
            return True
        print("Incorrect master password!")
    print("Too many incorrect attempts.")
    return False

def update_account():
    if not confirm_master_password():
        return
    website = input("Enter website: ").strip().lower()
    for account in accounts:
        if account["website"] == website:
            print("1. Update username")
            print("2. Update password")
            print("3. Update both")
            choice = input("Enter your Choice\n")
            if choice == "1":
                new_username = input("Enter new username: ").strip()
                account["username"]=new_username
                save_accounts()
                print("Username updated!")
                return
            elif choice == "2":
                new_password = getpass.getpass("Enter new password: ")
                account["password"]=new_password
                save_accounts()
                print("Password updated!")
                return
            elif choice == "3":
                new_username = input("Enter new username: ").strip()
                new_password = getpass.getpass("Enter new password: ")
                account["password"]=new_password
                account["username"]=new_username
                save_accounts()
                print("Account updated successfully!")
                return
            else:
                print("Choose a valid option.")
                return
    print("Account not found!")

def delete_account():
    if not confirm_master_password():
        return
    website = input("Enter website to delete: ").strip().lower()

    for account in accounts:
        if account["website"] == website:
            accounts.remove(account)
            save_accounts()
            print("Account deleted successfully!")
            return

    print("Account not found!")

from generate_password import generate_and_show_password

while True:
    print("\n===== PASSWORD MANAGER =====")
    print("1. Add Account")
    print("2. View Accounts")
    print("3. Search Account")
    print("4. Update Account")
    print("5. Delete Account")
    print("6. Generate Password")
    print("7. Reveal Password")
    print("8. Exit")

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
        generate_and_show_password()
    elif choice == "7":
        reveal_password()
    elif choice == "8":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")

