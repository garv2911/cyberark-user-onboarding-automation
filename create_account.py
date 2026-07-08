import csv
from encrypt import encrypt_password

def create_account(username, department, password):

    encrypted_password = encrypt_password(password)

    with open("vault_sample.csv", "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            username,
            department,
            encrypted_password
        ])

    print("--------------------------------")
    print("Account Created")
    print("Password Encrypted")
    print("Stored in Vault")