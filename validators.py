import re

def is_valid_name(name):
    cleaned = name.replace(" ", "").replace("-", "").replace("'", "")
    return cleaned.isalpha()

def is_valid_phone(phone):
    cleaned = phone.replace(" ", "").replace("-", "")
    return cleaned.isdigit()

def is_valid_email(email):
    pattern = "[^@]+@[^@]+\.[^@]+"
    return re.fullmatch(pattern, email) is not None

def is_valid_id(user_id):
    return user_id.isdigit()
