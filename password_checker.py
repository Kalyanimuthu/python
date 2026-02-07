import re

password = input("Enter password: ")

missing = []

if not re.search(r"[A-Z]", password):
    missing.append("Uppercase letter")

if not re.search(r"[a-z]", password):
    missing.append("Lowercase letter")

if not re.search(r"[0-9]", password):
    missing.append("Number")

if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
    missing.append("Symbol")

length = len(password)

if length < 6 or len(missing) >= 3:
    strength = "Weak"
elif length >= 6 and len(missing) == 1:
    strength = "Medium"
else:
    strength = "Strong"

print("\nPassword Strength:", strength)

if missing:
    print("Missing conditions:")
    for item in missing:
        print("-", item)
else:
    print("✅ All conditions satisfied!")
