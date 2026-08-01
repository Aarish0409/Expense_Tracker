import re

from getpass import getpass

from werkzeug.security import generate_password_hash, check_password_hash

from db import conn, cursor

def get_login_email():
    while True:
        email = input("Enter email: ").strip().lower()

        if not email:
            print("Email cannot be empty.\n")
            continue

        pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"

        if not re.match(pattern, email):
            print("Invalid Email Format.\n")
            continue

        return email


def validate_name():
    while True:
        full_name = input("Enter Full Name : ").strip()

        if not full_name:
            print("Name cannot be empty.\n")
            continue

        if len(full_name) < 3:
            print("Name must contain at least 3 characters.\n")
            continue

        if len(full_name) > 50:
            print("Name cannot exceed 50 characters.\n")
            continue

        if not all(ch.isalpha() or ch.isspace() for ch in full_name):
            print("Name should contain only alphabets and spaces.\n")
            continue

        return full_name


def validate_email():
    while True:
        email = input("Enter Email : ").strip().lower()

        if not email:
            print("Email cannot be empty.\n")
            continue

        pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"

        if not re.match(pattern, email):
            print("Invalid Email Format.\n")
            continue

        cursor.execute(
            """
            SELECT email FROM users
            WHERE email = %s
            """,
            (email,),
        )

        result = cursor.fetchone()

        if result:
            print("Email already exists.\n")
            continue

        return email


def validate_password():
    while True:
        password = input("Enter Password : ")

        if len(password) < 8:
            print("Password must contain at least 8 characters.\n")
            continue

        if len(password) > 30:
            print("Password cannot exceed 30 characters.\n")
            continue

        if not any(ch.isupper() for ch in password):
            print("Password must contain at least one uppercase letter.\n")
            continue

        if not any(ch.islower() for ch in password):
            print("Password must contain at least one lowercase letter.\n")
            continue

        if not any(ch.isdigit() for ch in password):
            print("Password must contain at least one digit.\n")
            continue

        special = "@#$%^&*!?"

        if not any(ch in special for ch in password):
            print("Password must contain at least one special character.\n")
            continue

        confirm = input("Confirm Password : ")

        if password != confirm:
            print("Passwords do not match.\n")
            continue

        return password


def register():
    print("\n========== REGISTER ==========\n")

    full_name = validate_name()
    email = validate_email()
    password = validate_password()
    password_hash = generate_password_hash(password)

    cursor.execute(
        """
        INSERT INTO users(full_name, email, password)
        VALUES(%s, %s, %s)
        """,
        (full_name, email, password_hash),
    )

    conn.commit()

    print("\nRegistration Successful!\n")


def login():
    print("\n========== LOGIN ==========\n")
    email = get_login_email()
    cursor.execute(
        """
                   SELECT user_id, full_name, password
                   from users WHERE email = %s
                   """,
        (email,),
    )
    user = cursor.fetchone()
    if not user:
        print("\nUser not found.\n")
        choice = input("""
            1. Try again
            2. Back

            Enter choice: """)

        if choice == "1":
            return login()

        else:
            return None

    password = getpass("Enter password: ")
    user_id = user[0]
    name = user[1]
    stored_password = user[2]

    if check_password_hash(stored_password, password):
        print("\nLogin Successful!")
        return user_id, name
    else:
        print("\nWrong Password.")
        return None
