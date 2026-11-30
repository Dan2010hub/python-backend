def validate_password():

    password = input("Enter your password: ")

    has_upper = False
    has_lower = False
    has_number = False

    for char in password:
        

        if char.isupper():
            has_upper = True

        elif char.islower():
            has_lower = True

        elif char.isdigit():
            has_number = True

    if len(password) < 8:
        print("Failed: Password must contain at least 8 characters.")

    if not has_upper:
        print("Failed: Password must contain an uppercase letter.")

    if not has_lower:
        print("Failed: Password must contain a lowercase letter.")

    if not has_number:
        print("Failed: Password must contain a number.")

    if len(password) >= 8 and has_upper and has_lower and has_number:
        print("Success! Your password is strong.")

    else:
        print("Make your password stronger!")

 
validate_password()