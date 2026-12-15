number = int(input("Please type in a number: "))

start = 1
while start <= number:
    if number == 1:
        print(number)
        break
    print(start)
    print(number)
    start += 1
    number -= 1
    if start == number:
        print(start)
        break