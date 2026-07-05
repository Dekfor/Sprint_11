import random, string

def generate_email():
    letters = ''.join(random.choices(string.ascii_lowercase, k=8))
    numbers = ''.join(random.choices(string.digits, k=4))
    return f"{letters}{numbers}@gmail.com"