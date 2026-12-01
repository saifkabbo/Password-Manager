import getpass
import json
import base64
from cryptography.fernet import InvalidToken
import os
import hmac

from encryption import generate_salt, derive_key, encrypt_data, decrypt_data

def create_vault():
    salt = generate_salt()

    while True:
        master_password = getpass.getpass("Create master password: ")
        if len(master_password) < 12:
            print("Master password must be at least 12 characters!")
            continue
        confirm_password = getpass.getpass("Confirm master password: ")

        if master_password == confirm_password:
            break

        print("Passwords do not match! Try again.")

    key = derive_key(master_password, salt)

    return salt, key


def save_vault(salt, encrypted_data):
    vault_data = {
        "salt": base64.b64encode(salt).decode(),
        "data": encrypted_data.decode()
    }

    with open("vault.json", "w") as file:
        json.dump(vault_data, file, indent=4)

def encrypt_accounts(accounts, key):
    accounts_json = json.dumps(accounts)
    encrypted_data = encrypt_data(accounts_json, key)
    return encrypted_data

def save_accounts(accounts, salt, key):
    encrypted_data = encrypt_accounts(accounts, key)
    save_vault(salt, encrypted_data)

def load_vault():
    with open("vault.json", "r") as file:
        vault_data = json.load(file)

    salt = base64.b64decode(vault_data["salt"])
    encrypted_data = vault_data["data"].encode()

    return salt, encrypted_data

def unlock_vault():
    salt, encrypted_data = load_vault()

    master_password = getpass.getpass("Enter master password: ")

    key = derive_key(master_password, salt)

    try:
        decrypted_data = decrypt_data(encrypted_data, key)
    except InvalidToken:
        print("Incorrect master password!")
        return None

    accounts = json.loads(decrypted_data)

    return accounts, salt, key

"""if __name__ == "__main__":
    salt, key = create_vault()

    test_accounts = [
        {
            "website": "example.com",
            "username": "testuser",
            "password": "FakePassword123"
        }
    ]

    save_accounts(test_accounts, salt, key)

    print("Vault saved successfully!")

    accounts, salt, key = unlock_vault()

    print("Vault unlocked successfully!")
    print("Accounts:", accounts)"""

def vault_exists():
    return os.path.exists("vault.json")

'''if __name__ == "__main__":
    print(vault_exists())'''

def start_vault():
    if vault_exists():
        result = unlock_vault()

        if result is None:
            return None

        return result

    else:
        salt, key = create_vault()
        save_accounts([], salt, key)
        return [], salt, key

'''if __name__ == "__main__":
    salt, key = create_vault()
    print("Vault credentials created successfully!")'''

def verify_master_password(password, salt, key):
    entered_key = derive_key(password, salt)
    return hmac.compare_digest(entered_key, key)




















