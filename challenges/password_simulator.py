correct_password = "123456"
attempts_left = 3

while attempts_left > 0:
    guess = input("Enter your password:")
    if guess == correct_password:
        print("Acess granted")
        break
    else:
        attempts_left -=1
        if attempts_left > 0:
            print(f"Wrong password. You have {attempts_left} attempts left.")
        else:
            print("Account Locked")