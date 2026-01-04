# Password Security Tool with Login
# Basic Python, terminal-based

def check_password_strength(password):
    length = len(password)

    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False

    for ch in password:
        if ch.isupper():
            has_upper = True
        elif ch.islower():
            has_lower = True
        elif ch.isdigit():
            has_digit = True
        else:
            has_special = True

    score = 0
    if length >= 8:
        score += 1
    if has_upper:
        score += 1
    if has_lower:
        score += 1
    if has_digit:
        score += 1
    if has_special:
        score += 1

    if score <= 2:
        return "Weak"
    elif score == 3:
        return "Moderate"
    else:
        return "Strong"


while True:
    print("\n--- Password Security Tool ---")
    print("1. Check Password Strength")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        pwd = input("Enter password to check: ")
        result = check_password_strength(pwd)
        print("Password Strength:", result)

    elif choice == "2":
        username = input("Enter username: ")
        pwd = input("Enter password: ")
        result = check_password_strength(pwd)
        print(f"\nLogin Details:")
        print(f"Username: {username}")
        print(f"Password Strength: {result}")

    elif choice == "3":
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Please try again.")
