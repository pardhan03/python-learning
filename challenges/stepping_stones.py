numbers = [4, -3, 12, 7, 0, -8, 22]

for num in numbers:
    if num < 0:
        continue
    
    if num > 0 and num % 2 == 0:
        print(num)