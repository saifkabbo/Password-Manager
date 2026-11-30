import json

# accounts = [{
#         "website": "google",
#         "username": "username",
#         "password": "password"
#     }]

# with open('accounts.json',"w") as file:
#     json.dump(accounts,file,indent=4)

try:
    with open("accounts.json", "r") as file:
        accounts = json.load(file)

except FileNotFoundError:
    accounts = []

    with open("accounts.json", "w") as file:
        json.dump(accounts, file, indent=4)

print("Accounts loaded:", accounts)