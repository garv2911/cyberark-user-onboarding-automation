import csv

from generate_password import generate_password
from create_safe import create_safe
from create_account import create_account

safe_created = False

with open("employees.csv", newline="") as file:

    reader = csv.DictReader(file)

    for employee in reader:

        if not safe_created:
            create_safe("HR_Safe")
            safe_created = True

        password = generate_password()

        create_account(
            employee["Username"],
            employee["Department"],
            password
        )

print("All Employees Processed Successfully.")