import random
import string

def generate_password(length):
    
    letters = string.ascii_letters
    digits = string.digits
    symbols = string.punctuation
    
    all_characters = letters + digits + symbols

    
    password = [
        random.choice(letters),
        random.choice(digits),
        random.choice(symbols)
    ]

    
    for i in range(length - 3):
        password.append(random.choice(all_characters))

    
    random.shuffle(password)

    
    return "".join(password)

# User input
length = int(input("Enter password length: "))

if length < 3:
    print("Password length should be at least 3")
else:
    password = generate_password(length)
    print("Generated Password:", password)