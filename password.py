import re
def check_password_strength(password):

    
    cap = bool(re.search(r'[A-Z]', password))
    
    small = bool(re.search(r'[a-z]', password))
    
    nums = bool(re.search(r'[0-9]', password))
    
    special = bool(re.search(r'[!@#$%^&*()~]', password))
   
    p_len = len(password_key)
  
    pwd_require = []

    if p_len < 8 :
        pwd_require.append(f"Minium 8 characters long.")
    if not cap:
        pwd_require.append("Contain at least one Capital letter.")
    if not small:
        pwd_require.append("Contain at least one small letter.")
    if not nums:
        pwd_require.append("Contain at least one digit.")
    if not special:
        pwd_require.append("Contain at least one special [!@#$%^&*()~] character.")

    if not pwd_require:
        return True, "Strong password."
    else:
        return False, pwd_require

password_key = input("Enter Password : ")

strong,feed = check_password_strength(password_key)

if strong:
    print(f"'{password_key}' is strong password.")
else:
    print(f"Password '{password_key}' is weak password. ")
    for requirement in feed:
        print(f"# {requirement}")