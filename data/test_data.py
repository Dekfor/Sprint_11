from data.helpers import generate_email

PASSWORD = "Password12345!"


def registration_data():
    email = generate_email()
    return {
        "email": email,
        "password": PASSWORD,
        "submitPassword": PASSWORD
    }

def login_data(email):
    return {
        "email": email,
        "password": PASSWORD
    }

def listing_data():
    return {
        "name": "Яблоко",
        "category": "Авто",
        "condition": "Новый",
        "city": "Москва",
        "description": "",
        "price": "0"
    }

def updated_listing_data():
    return {
        "name": "Слива",
        "category": "Авто",
        "condition": "Новый",
        "city": "Москва",
        "description": "",
        "price": "100"
    }
