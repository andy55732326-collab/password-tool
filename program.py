# Password Tool
# Generate a random secure password, or check how strong a password is.

import random
import string
import re

print("")
print("=================")
print("Password Tool")
print("=================")
print("")

while True:
    print("1. Generate a random password")
    print("2. Check password strength")
    print("3. Quit")

    choice = input("choose an option 1,2, or 3: ")

    if choice == "1":
        length = int(input("How long should be the password be? "))
        characters = string.ascii_letters + string.digits + string.punctuation

        password = ""
        for i in range(length):
            password = password + random.choice(characters)

        print("Your new password: ", password)

    elif choice == "2":
        password = input("Enter a password to check: ")

        score = 0

        if len(password) >= 8:
            score = score + 1
        if re.search(r"[A-Z]", password):
            score = score + 1
        if re.search(r"[a-z]", password):
            score = score + 1
        if re.search(r"[0-9]", password):
            score = score + 1
        if re.search("[" + re.escape(string.punctuation) + "]", password):
            score = score + 1

        if score <= 2:
            strength = "weak"
        elif score <= 4:
            strength = "medium"
        else:
            strength = "strong"

        print("Password strength: ", strength, score, "/5 checks passed")

    elif choice == "3":
        break
    else:
        print("Please choose a valid option. ")

print("Goodbye")







