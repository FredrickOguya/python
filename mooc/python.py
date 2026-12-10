string = input("Please type in a string: ")
sub = input("Please type in a substring: ")

first = string.find(sub)

if first == -1:
    print("The substring does not occur twice in the string.")
else:
    start_search = first + len(sub)
    second = string.find(sub, start_search)

    if second == -1:
        print("The substring does not occur twice in the string.")
    else:
        print(f"The second occurrence of the substring is at index {second}.")
