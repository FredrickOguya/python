# Write your solution here
# Write your solution here
year = int(input("Please type in a year: "))

inpYear = year
leap_year = False

while True:
  year = year + 1
  if year % 100 == 0:
    if year %400 == 0:
      leap_year = True
      break
  elif year % 4 == 0:
    leap_year = True
    break

if leap_year:
  print(f"The next leap year after {inpYear}  is {year}")
