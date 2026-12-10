string = input("Please type in string: ")


i = len(string) + 1


while i > 0:
  print(string[i: len(string) + 1] )
  i -= 1