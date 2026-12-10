word = input("Word: ")
space = 28 - len(word)

print("*" * 30)
print("*" + " " * int(space/2) + word + " " * (space - int(space/2)) + "*")
print("*" * 30)
