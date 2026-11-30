import secrets
import string

def generate_password(length=16):
    characters = string.ascii_letters+string.digits+string.punctuation
    password = ""

    for i in range(length):
        password+=secrets.choice(characters)
    return password
def generate_and_show_password():
    length = int(input("Enter password length\n"))
    password = generate_password(length)
    print("Generated password: ",password)
    return password

if __name__ == "__main__":
    generate_and_show_password()
# print('length of the password:',len(password))
