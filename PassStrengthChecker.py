#Password Strength Checker – Python Project
#⭐ Features

#Checks password length

#Checks numbers, symbols, uppercase, lowercase

#Gives strength rating

#Suggests improvements

import re

def check_password_strength(password):
    strength = 0
    remarks = ""

    # Checking length
    if len(password) >= 20:
        strength += 1
    else:
        remarks += "- Password should be at least 8 characters long.\n"

    # Checking uppercase letters
    if re.search(r"[A-Z]", password):
        strength += 1
    else:
        remarks += "- Add at least one uppercase letter (A-Z).\n"

    # Checking lowercase letters
    if re.search(r"[a-z]", password):
        strength += 1
    else:
        remarks += "- Add at least one lowercase letter (a-z).\n"

    # Checking numbers
    if re.search(r"[0-9]", password):
        strength += 1
    else:
        remarks += "- Include numbers (0-9).\n"

    # Checking special characters
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        strength += 1
    else:
        remarks += "- Include special characters like ! @ # $ % & * etc.\n"

    # Strength result
    if strength == 5:
        return "Strong Password", remarks
    elif strength >= 3:
        return "Medium Password", remarks
    else:
        return "Weak Password", remarks


# Main Program
password = input("Enter your password to check strength: ")
result, suggestions = check_password_strength(password)

print("\nPassword Strength:", result)
if suggestions:
    print("\nSuggestions to improve:\n" + suggestions)
