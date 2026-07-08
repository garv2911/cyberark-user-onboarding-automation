import csv
from decrypt import decrypt_password

def view_vault():

    print("\n=========== PASSWORD VAULT ===========\n")

    with open("vault.csv", newline="") as file:

        reader = csv.DictReader(file)

        for row in reader:

            password = decrypt_password(
                row["EncryptedPassword"]
            )

            print(f"Username   : {row['Username']}")
            print(f"Department : {row['Department']}")
            print(f"Password   : {password}")

            print("--------------------------------")