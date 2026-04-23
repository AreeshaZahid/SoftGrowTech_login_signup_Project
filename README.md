# SoftGrowTech_login_signup_Project
# Login & Signup System (Python)

## Project Overview

This project is a **Login & Signup System** built using Python. It demonstrates how authentication systems work by allowing users to:

* Register (Signup)
* Login (Authentication)
* Store credentials securely
* Update passwords

## Objectives

* Understand user authentication flow
* Learn file handling in Python
* Implement password security using hashing
* Build structured and modular programs


## Features

* ✅ User Signup (Registration)
* ✅ User Login (Validation)
* ✅ Password Hashing (Security)
* ✅ Duplicate Username Check
* ✅ Password Validation (minimum length)
* ✅ Change Password Option
* ✅ Menu-driven Interface
* ✅ Persistent Storage using File Handling

## How It Works

### 🔹 1. Signup Process

1. User enters username and password
2. System checks if username already exists
3. Password is validated (minimum length)
4. Password is hashed using SHA-256
5. Data is stored in `users.txt`

### 🔹 2. Login Process

1. User enters username and password
2. Entered password is hashed
3. System compares credentials with stored data
4. If matched → Login successful
5. User is redirected to dashboard

### 🔹 3. Dashboard

After login, user can:

* Change password
* Logout

### 🔹 4. Password Security

Passwords are **not stored as plain text**.

Instead:

* They are converted into a hashed format
* This improves security and prevents exposure

Example:
password → 5e884898da280471...

### Loops
`while True` loop keeps the program running continuously.

### Hashing
Used for password security:

### File Handling
Stores user data permanently.

## Future Improvements
* Add login attempt limits
* Implement OTP/email verification
* Use JSON or SQLite database
* Build GUI using Tkinter
* Convert to web app using Flask/Django

## Limitations
* Uses basic file storage (not a database)
* No advanced encryption beyond hashing
* No multi-user session handling

## Learning Outcomes

By completing this project, i understand:

* Authentication systems
* File handling in Python
* Password security basics
* Program structure and logic building


