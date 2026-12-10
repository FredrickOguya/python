string = input("Please type in a string: ")
if string[len(string) - 2] == string[1]:
  print(f"The second and the second last characters are {string[1]}")
  print(f"{string[len(string) - 2]} {string[1]}")
else:
  print("The second and the second last characters are different")
  print(f"{string[len(string) - 2]} {string[1]}")