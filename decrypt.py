from cryptography.fernet import Fernet

with open("secret.key", "rb") as file:
    key = file.read()

cipher = Fernet(key)

def decrypt_password(password):

    decrypted = cipher.decrypt(password.encode())

    return decrypted.decode()