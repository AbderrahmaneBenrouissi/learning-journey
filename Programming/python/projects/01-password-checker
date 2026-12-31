print("=== Password Strength Checker ===")
password = input("Enter your password to check: ")
common_passwords = {"123456", "password", "12345678", "qwerty", "admin", "111111","root","letmein","monkey","dragon"}

length_ok = len(password) >= 8
has_upper = not password.islower()
has_lower = not password.isupper()
has_digit = any(char.isdigit() for char in password)
has_symbol = not password.isalnum()
not_common = password.lower() not in common_passwords

if password  in common_passwords:
    strength = "Very Weak ❌ (Common password)" 
elif length_ok and has_upper and has_lower and has_digit and has_symbol and not_common:
    strength = "Strong 💪"
elif length_ok and (has_upper or has_lower) and (has_digit or has_symbol) and not_common        :
    strength = "Medium ⚠️"
else:
    strength = "Weak ❌"
    
print(f"\nPassword: {password}")
print(f"Length: {len(password)} characters")
print(f"Strength: {strength}")

print("\nTips to improve:")
if not length_ok:
    print("- Use at least 8 characters.")
if not has_upper:
    print("- Add at least one uppercase letter.")
if not has_lower:
    print("- Add at least one lowercase letter.")
if not has_digit:
    print("- Add at least one number.")
if not has_symbol:
    print("- Add at least one special character(!,#,%,&,+,-,*,@).")
if not not_common:
        print("- Avoid common passwords like 123456 or password.")
