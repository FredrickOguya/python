
password = input("password: ")
while True:
  confirm = input("Repeat password: ")
  if confirm == password:
    print("User account created!")
    break
  else:
    print("They do not match!")
