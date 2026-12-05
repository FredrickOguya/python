giftValue = int(input("Value of gift: "))
tax = 1

if 4999 < giftValue < 25000:
  tax = (100 + (giftValue - 5000) * 0.08)
elif 24999 < giftValue < 55000:
  tax = (1700 + (giftValue - 25000) * 0.1)
elif 54999 < giftValue < 200000:
  tax = (4700 + (giftValue - 55000) * 0.12)
elif 199999 < giftValue < 1000000:
  tax = (22100 + (giftValue - 200000) * 0.15)
elif giftValue > 1000000:
  tax = (142100 + (giftValue - 1000000) * 0.17)

if giftValue < 5000:
  print("No tax!")
else:
  print(f"Amount of tax: {tax} euros")