import re

def normalize_phone(phone_number):
    phone_number = phone_number.strip()
    phone_number = re.sub(r"[^\d+]", "", phone_number)
    
    if phone_number.startswith("+38"):
        return phone_number
    elif phone_number.startswith("380"):
        return "+" + phone_number
    elif phone_number.startswith("+"):
        return phone_number
    else:
        return "+38" + phone_number