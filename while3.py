correct_username = "student"
correct_password = "1234"
attempts = 0
max_attempts = 3

while attempts < max_attempts:
    print(f"\nAttempt {attempts + 1} of {max_attempts}")
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == correct_username and password == correct_password:
        print("\n✅ Login Successful! Welcome,", username, "👋")
        break
    else:
        attempts = attempts + 1
        remaining = max_attempts - attempts

        if remaining > 0:
            print(f"❌ Wrong details! {remaining} attempts left")
        else:
            print("\n🔒 Account Locked! Too many failed attempts")