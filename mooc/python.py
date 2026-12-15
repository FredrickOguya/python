sentence = input("Please type in a sentence: ")

count = 0
print(sentence[0])
while count < len(sentence):
    if(sentence[count] == " "):
        print(sentence[count+1])
    count+=1
