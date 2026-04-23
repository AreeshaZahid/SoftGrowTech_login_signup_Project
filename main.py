import hashlib
import getpass
import os

FILE_NAME = "users.txt"

# Ensure file exists
if not os.path.exists(FILE_NAME):
    open(FILE_NAME, "w").close()


# Function to hash password
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


# Function to check if user exists
def user_exists(username):
    with open(FILE_NAME, "r") as file:
        for line in file:
            data = line.strip().split(",")
            if data[0] == username:
                return True
    return False


# Signup function
def signup():
    print("\n--- SIGNUP ---")
    username = input("Enter username: ")

    if user_exists(username):
        print("❌ Username already exists!")
        return

    password = getpass.getpass("Enter password: ")

    if len(password) < 6:
        print("❌ Password must be at least 6 characters!")
        return

    hashed = hash_password(password)

    with open(FILE_NAME, "a") as file:
        file.write(f"{username},{hashed}\n")

    print("✅ Signup successful!")


# Login function
def login():
    print("\n--- LOGIN ---")
    username = input("Enter username: ")
    password = getpass.getpass("Enter password: ")

    hashed = hash_password(password)

    with open(FILE_NAME, "r") as file:
        for line in file:
            data = line.strip().split(",")
            if data[0] == username and data[1] == hashed:
                print(f"✅ Welcome, {username}!")
                user_dashboard(username)
                return

    print("❌ Invalid username or password!")


# Dashboard after login
def user_dashboard(username):
    while True:
        print(f"\n--- {username}'s Dashboard ---")
        print("1. Change Password")
        print("2. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            change_password(username)
        elif choice == "2":
            print("Logged out.")
            break
        else:
            print("Invalid choice!")


# Change password
def change_password(username):
    new_password = getpass.getpass("Enter new password: ")

    if len(new_password) < 6:
        print("❌ Password too short!")
        return

    hashed = hash_password(new_password)

    lines = []
    with open(FILE_NAME, "r") as file:
        lines = file.readlines()

    with open(FILE_NAME, "w") as file:
        for line in lines:
            data = line.strip().split(",")
            if data[0] == username:
                file.write(f"{username},{hashed}\n")
            else:
                file.write(line)

    print("✅ Password updated successfully!")


# Main menu
def main():
    while True:
        print("\n==== LOGIN SYSTEM ====")
        print("1. Signup")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            signup()
        elif choice == "2":
            login()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")


# Run program
main()