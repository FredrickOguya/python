# Write your solution here
print("Please type in integer numbers. Type in 0 to finish.")
count = 0
sum = 0
positive = 0
negative = 0
while True:
  number = int(input("Number: "))
  if number == 0:
    break
  if number > 0:
    positive += 1
  else:
    negative += 1
  count += 1
  sum += number
  mean = sum / count
print(f"... the program asks for numbers\nNumbers typed in {count}\nThe sum of the numbers is {sum}\nThe mean of the numbers is {mean}\nPositive numbers {positive}\nNegative numbers {negative}")