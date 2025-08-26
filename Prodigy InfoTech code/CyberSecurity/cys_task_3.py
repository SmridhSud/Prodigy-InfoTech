import re

def check_password_strength(password):
    strength = 0
    feedback = []

    # Criteria checks
    if len(password) >= 8:
        strength += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    if re.search(r"[A-Z]", password):
        strength += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    if re.search(r"[a-z]", password):
        strength += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    if re.search(r"[0-9]", password):
        strength += 1
    else:
        feedback.append("Include at least one digit.")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        strength += 1
    else:
        feedback.append("Include at least one special character (!@#$ etc.).")

    # Strength rating
    if strength == 5:
        rating = "Very Strong ✅"
    elif strength == 4:
        rating = "Strong 👍"
    elif strength == 3:
        rating = "Moderate ⚠️"
    elif strength == 2:
        rating = "Weak ❌"
    else:
        rating = "Very Weak ❌❌"

    return rating, feedback


if __name__ == "__main__":
    print("=== Password Complexity Checker ===")
    pwd = input("Enter a password to check: ")

    rating, feedback = check_password_strength(pwd)
    print(f"\nPassword Strength: {rating}")
    if feedback:
        print("Suggestions to improve:")
        for f in feedback:
            print(" -", f)
