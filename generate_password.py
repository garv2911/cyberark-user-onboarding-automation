import secrets
import string

def generate_password():

    alphabet = string.ascii_letters

    alphabet += string.digits

    alphabet += "@#$%"

    password = ''.join(
        secrets.choice(alphabet)
        for _ in range(20)
    )

    return password