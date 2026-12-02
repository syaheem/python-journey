# Password Security Checker & Retry Guard
#
# Write your solution inside main()

def main():
    special_chars = "!@#$%^&*"
    attempt = 0
    created = False
    while True:
        user = input("Please create a new password: ")
        has_digit = False
        has_lower = False
        has_upper = False
        has_special = False
        for i in user:
            if i.isdigit():
                has_digit = True
            if i.islower():
                has_lower = True
            if i.isupper():
                has_upper = True
            if i in special_chars:
                has_special = True
        if has_digit == True and has_lower == True and has_upper == True and has_special == True and len(user) >= 8:
            print("Password is valid and created")
            with open("password.txt","w") as file:
                file.write(user)
                created = True
                break
        else:
            if len(user) < 8:
                print("-Must be at least 8 characters")
            if not has_digit:
                print("-Must include a digit")
            if not has_lower:
                print("-Must have lowercase letter")
            if not has_upper:
                print("-Must have uppercase letter")
            if not has_special:
                print("-Must have special chracter")
            attempt += 1
        if attempt == 3:
            print("Attempt limit is reached !")
            break
    if created:
        with open("password.txt","r") as file:
            saved_password = file.read().strip()
        login_attempt = 0
        while True:
            guess = input("Login - enter your password: ")
            if guess == saved_password:
                print("Access granted !")
                break
            else:
                login_attempt += 1
                print(f"login attempt left: {3 - login_attempt}")
            if login_attempt == 3:
                print("Login attempt limit is reached ! ")
                break

        
       

if __name__ == "__main__":
    main()
