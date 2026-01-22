import os
os.system("cls")

def is_valid_email(email: str) -> bool:
    allowed_chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_@."
    
    if "@" not in email:
        return False
    
    if email.startswith("@"):
        return False
    
    for ch in email:
        if ch not in allowed_chars:
            return False
    return True

print(is_valid_email("john@gmail.com"))     
print(is_valid_email("@lily.mail.ru"))      
print(is_valid_email("ali.hotmail.ru"))     