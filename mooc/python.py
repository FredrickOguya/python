string = input("Please type in a word: ")
char = input("Please type in a character: ")

for i in range(len(string)):
  if string[i] == char and i + 3 <= len(string):
    print(string[i: i+3])