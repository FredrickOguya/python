number = int(input("Please type in a number: "))
i = 1

while i <= number:
    multiplier = 1
    while multiplier <= number:
        print(f"{i} X {multiplier}")
        multiplier += 1
    i+=1
