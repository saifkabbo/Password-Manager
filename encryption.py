import json
import base64
import os

from cryptography.fernet import Fernet  # noqa: I001
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

def generate_key():
    key = Fernet.generate_key()
    return key

def encrypt_data(data,key):
    fernet = Fernet(key)
    encrypted_data = fernet.encrypt(data.encode())
    return encrypted_data

def decrypt_data(encrypted_data,key):
    fernet = Fernet(key)
    decrypted_data = fernet.decrypt(encrypted_data)
    return decrypted_data.decode()

'''
if __name__ == "__main__":
    key = generate_key()

    # wrong_key = generate_key()

    message = "MySecret123"

    encrypted = encrypt_data(message, key)
    print("Encrypted:", encrypted)

    # decrypted = decrypt_data(encrypted, wrong_key)
    decrypted = decrypt_data(encrypted,key)
    print("Decrypted:", decrypted)

'''

def derive_key(password,salt):
    kdf = Scrypt(
        salt=salt,
        length=32,
        n=2**14,
        r=8,
        p=1
    )
    key = base64.urlsafe_b64encode(kdf.derive(password.encode()))
    return key

"""if __name__ == "__main__":
    password = "MyMasterPassword123"
    salt = os.urandom(16)

    key1 = derive_key(password, salt)
    key2 = derive_key(password, salt)

    print("Key 1:", key1)
    print("Key 2:", key2)
    print("Same key:", key1 == key2)"""

def generate_salt():
    return os.urandom(16)

"""if __name__ == "__main__":
    password = "MyMasterPassword123"
    salt = generate_salt()

    key = derive_key(password, salt)

    message = "MySecretPassword123"

    encrypted = encrypt_data(message, key)
    print("Encrypted:", encrypted)

    decrypted = decrypt_data(encrypted, key)
    print("Decrypted:", decrypted)"""

