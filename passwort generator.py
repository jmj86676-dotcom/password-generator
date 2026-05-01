import random
import string

def generate_password(length, use_upper, use_digits, use_symbols):
    characters = string.ascii_lowercase

    if use_upper:
        characters += string.ascii_uppercase
    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    password = "".join(random.choice(characters) for _ in range(length))
    return password

# User input
try:
    length = int(input("Enter password length: "))

    print("\nInclude the following in your password?")
    upper = input("Uppercase letters (A-Z)? (y/n): ").lower() == 'y'
    digits = input("Numbers (0-9)? (y/n): ").lower() == 'y'
    symbols = input("Special characters (!@#$)? (y/n): ").lower() == 'y'

    password = generate_password(length, upper, digits, symbols)

    print("\nGenerated Password:", password)

except ValueError:
    print("Invalid input! Please enter a valid number.")
    
