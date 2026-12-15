number = int(input("Please type in a number: "))
init = 1
while init <= number:
    if init == number:
        break
    print(f"{init+1}")
    print(f"{init}")
    init += 2
if number % 2 == 1:
    print(number)
