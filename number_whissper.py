number = int(input("Enter a number -> "))
print(f"Entered number: {number}")

if number % 5 == 0 and number % 3 == 0:
    print("Jackpot")
elif number % 5 == 0:
    print("High Five")
elif number % 3 == 0:
    print("Triplet threat")
else:
    print(f"Number: {number}")