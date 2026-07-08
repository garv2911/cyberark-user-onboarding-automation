from cryptography.fernet import Fernet

with open("secret.key", "rb") as file:
    key = file.read()

cipher = Fernet(key)

def encrypt_password(password):

    encrypted = cipher.encrypt(password.encode())

    return encrypted.decode()