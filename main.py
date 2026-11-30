accounts = []

def add_account():
    website = input("Enter website: ")
    username = input("Enter username: ")
    password = input("Enter password: ")

    account = {
        "website": website,
        "username": username,
        "password": password
    }

    accounts.append(account)
    print("Account added successfully!")


def view_accounts():
    print(accounts)

while True:

    print("\n===== PASSWORD MANAGER =====")
    print("1. Add Account")
    print("2. View Accounts")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_account()

    elif choice == "2":
        view_accounts()

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")