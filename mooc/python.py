# Write your solution here

story = ""
prev = ""

while True:
    word = input("Please type in a word: ")

    if word == "end":
        break

    if word == prev:
        break
    story += word + " "
    prev = word

print(story)