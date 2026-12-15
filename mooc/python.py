
while True:
    multiple = 1
    index = 1
    number = int(input("Please type in a number: "))
    if number < 1:
        break
    else:
        while number >= index:
            multiple *= index
            index += 1
        print(f"The factorial of the number {number} is {multiple}")
        multiple = 1
print("Thanks and bye!")    