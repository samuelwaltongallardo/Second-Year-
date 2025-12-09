#Leer una cadena y contar cuántas vocales contiene.

sentence = input("Enter a string and see how many vowels it has: ") #This one is correct but it's too long
iterator = 0

#for character in sentence:
#    if character == "a" or character == "e" or character == "i" or character == "o" or character == "u" or character == "A" or character == "E" or character == "I" or character == "O" or character == "U":
#        iterator+=1
#print(f"There is/are {iterator} vowels in this string")

for character in sentence: #This one is not correct but it can work JAJJAAJAJJAJA
    match character:
        case "a"|"e"|"i"|"o"|"u"|"A"|"E"|"I"|"O"|"U":
            iterator+=1
print(f"There are {iterator} vowels in this string")
