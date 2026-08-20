# Cyber Security - Project 1
# Password Strength Checker

password = input("Enter your password: ")

has_upper = False
has_number = False
has_symbol = False

# Checking the characters in the password
for ch in password:

    if ch.isupper():
         has_upper = True

    elif ch.isdigit():
         has_number = True

    elif not ch.isalnum():
         has_symbol = True

# Checking password length
length = len(password)

# Checking password strength
if length < 6:
    print("Password Strength: Weak")

elif length >= 6 and has_upper and has_number:

    if has_symbol:
        print("Password Strength: Strong")
    else:
        print("Password Strength: Medium")

else:
    print("Password Strength: Weak")