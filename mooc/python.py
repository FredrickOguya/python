# Write your solution here
tries = 0
while True:
    pin = input("PIN: ")
    if pin == "4321":
        tries = tries + 1
        if tries == 1:
            print("Correct! It only took you one single attempt!")
        else:
            print(f"Correct! It took you {tries} attempts")
        break
    else:
      print("Wrong")
      tries = tries + 1