@@ -0,0 +1,32 @@
import random
import string
def generate_password(length=12):
    # Define possible characters: letters, digits, symbols
    letters = string.ascii_letters  # a-z and A-Z
    digits = string.digits          # 0-9
    symbols = string.punctuation    # !@#$%^&*() etc.
    # Combine all characters
    all_chars = letters + digits + symbols
    # Ensure the password has at least one of each type
    password = [
        random.choice(letters),
        random.choice(digits),
        random.choice(symbols)
    ]
    # Fill the rest of the password length with random choices
    password += random.choices(all_chars, k=length - 3)
    # Shuffle to avoid predictable pattern
    random.shuffle(password)
    return ''.join(password)
# Ask user for desired password length
try:
    user_length = int(input("Enter password length (minimum 6): "))
    if user_length < 6:
        print("Password length too short. Using default of 12.")
        user_length = 12
except ValueError:
    print("Invalid input. Using default length of 12.")
    user_length = 12
# Generate and print the password
new_password = generate_password(user_length)
print("Your secure password is:", new_password)