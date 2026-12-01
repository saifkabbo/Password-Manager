from cryptography.fernet import Fernet  # noqa: I001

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