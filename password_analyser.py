import re

def check_password_strength(password):
    strength = 0
    remarks = []

    # Check conditions
    if len(password) >= 8:
        strength += 1
    else:
        remarks.append("Password should be at least 8 characters long.")

    if re.search(r"[A-Z]", password):
        strength += 1
    else:
        remarks.append("Add at least one uppercase letter.")

    if re.search(r"[a-z]", password):
        strength += 1
    else:
        remarks.append("Add at least one lowercase letter.")

    if re.search(r"[0-9]", password):
        strength += 1
    else:
        remarks.append("Add at least one number.")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        strength += 1
    else:
        remarks.append("Add at least one special character (!@#$ etc.).")

    # Final Result
    if strength == 5:
        print("✅ Strong Password!")
    elif 3 <= strength < 5:
        print("⚠️ Medium Strength Password.")
    else:
        print("❌ Weak Password!")

    print("Suggestions:")
    for remark in remarks:
        print("-", remark)

# Test Example
if __name__ == "__main__":
    user_password = input("Enter your password: ")
    check_password_strength(user_password)
