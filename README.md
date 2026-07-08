# CyberArk User Onboarding Automation (Python)

## Overview

This project is a Python-based simulation of a **CyberArk Privileged Access Management (PAM)** onboarding workflow. It demonstrates how privileged accounts can be onboarded, assigned strong passwords, encrypted before storage, and managed through a simple command-line interface.

> **Note:** This project is for learning purposes and is **not connected to a real CyberArk environment**. It simulates the core concepts behind privileged account management.

---

## Features

* Read employee details from a CSV file.
* Generate strong random passwords.
* Simulate Safe creation.
* Simulate privileged account onboarding.
* Encrypt passwords before storing them.
* Store credentials in a simulated vault.
* Decrypt passwords when viewing the vault.
* Modular Python code for easy maintenance.

---

## Project Structure

```text
CyberArk_Project/
│
├── employees.csv
├── vault.csv                # Generated at runtime (ignored by Git)
├── secret.key               # Generated locally (ignored by Git)
├── generate_key.py
├── encrypt.py
├── decrypt.py
├── generate_password.py
├── create_safe.py
├── create_account.py
├── view_vault.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Technologies Used

* Python 3
* Cryptography (Fernet Encryption)
* CSV Module
* Random
* String

---

## Installation

Clone the repository:

```bash
git clone https://github.com/<your-username>/cyberark-user-onboarding-automation.git
```

Move into the project directory:

```bash
cd cyberark-user-onboarding-automation
```

Install the required package:

```bash
pip install -r requirements.txt
```

---

## Generate the Encryption Key

Run the following command once:

```bash
python generate_key.py
```

This creates a local encryption key named:

```text
secret.key
```

This file is excluded from Git using `.gitignore`.

---

## Run the Project

```bash
python main.py
```

---

## Sample Workflow

1. Read employees from `employees.csv`
2. Generate a strong password
3. Simulate Safe creation
4. Create privileged account
5. Encrypt password
6. Store encrypted password in `vault.csv`
7. Display decrypted credentials when viewing the vault

---

## Example Output

```text
Creating Safe...
Safe Created Successfully

Creating Privileged Account
Username : jdoe
Department : Finance

Password Encrypted
Stored in Vault

Creating Privileged Account
Username : asmith
Department : IT

Password Encrypted
Stored in Vault

All Employees Processed Successfully.
```

---

## Security Notes

* Passwords are encrypted before being stored.
* Encryption uses the Fernet implementation from the `cryptography` library.
* The encryption key (`secret.key`) is never committed to Git.
* The generated vault (`vault.csv`) is ignored by Git to avoid storing sensitive information.

---

## Learning Objectives

This project demonstrates:

* File handling
* Modular programming
* Password generation
* Symmetric encryption
* Secure credential storage
* Python scripting
* Basic Privileged Access Management (PAM) concepts

---

## Future Improvements

* Menu-driven CLI
* Administrator authentication
* Password rotation
* Account search
* Audit logging
* REST API integration
* Mock CyberArk server
* Active Directory integration
* Docker support
* Unit testing
* GitHub Actions CI/CD

---

## Disclaimer

This project is intended for educational purposes only. It simulates CyberArk-like workflows and is **not an official CyberArk product or implementation**.
