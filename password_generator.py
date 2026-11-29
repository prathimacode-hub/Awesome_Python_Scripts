"""Password Generator

Generates a random, secure password based on the length and
character types the user chooses.
"""

import secrets
import string


def ask_yes_no(question):
    """Ask a yes/no question and return True for yes."""
    while True:
        answer = input(f"{question} (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please enter y or n.")


def ask_length():
    """Ask for a password length between 4 and 128."""
    while True:
        value = input("Password length (4-128): ").strip()
        if value.isdigit() and 4 <= int(value) <= 128:
            return int(value)
        print("Please enter a number between 4 and 128.")


def generate_password(length, use_upper, use_digits, use_symbols):
    """Build a password containing at least one of each chosen type."""
    pools = [string.ascii_lowercase]
    if use_upper:
        pools.append(string.ascii_uppercase)
    if use_digits:
        pools.append(string.digits)
    if use_symbols:
        pools.append(string.punctuation)

    # Guarantee one character from every selected pool
    password = [secrets.choice(pool) for pool in pools]

    # Fill the rest from all selected characters combined
    all_chars = "".join(pools)
    password += [secrets.choice(all_chars) for _ in range(length - len(password))]

    # Shuffle so the guaranteed characters are not always at the start
    secrets.SystemRandom().shuffle(password)
    return "".join(password)


def main():
    print("=== Password Generator ===")
    length = ask_length()
    use_upper = ask_yes_no("Include uppercase letters?")
    use_digits = ask_yes_no("Include numbers?")
    use_symbols = ask_yes_no("Include symbols?")

    print("\nYour password:", generate_password(length, use_upper, use_digits, use_symbols))


if __name__ == "__main__":
    main()
