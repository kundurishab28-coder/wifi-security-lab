
import re

def check_password(password):
    score = 0

    if len(password) >= 8:
        score += 1

    if re.search(r"[A-Z]", password):
        score += 1

    if re.search(r"[a-z]", password):
        score += 1

    if re.search(r"[0-9]", password):
        score += 1

    if re.search(r"[^A-Za-z0-9]", password):
        score += 1

    if score <= 2:
        return "WEAK"

    elif score <= 4:
        return "MEDIUM"

    else:
        return "STRONG"


if __name__ == "__main__":
    password = input("Enter test password: ")
    print("Password Strength:", check_password(password))
