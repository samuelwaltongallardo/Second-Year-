#Construir una nueva cadena con todos los caracteres de la cadena original, pero duplicando cada vocal.
string = input("Enter a new string so it can duplicate the vowels ")
newString = ""
for character in string:
    if character == "a" or character == "e" or character == "i" or character == "o" or character == "u" or character == "A" or character == "E" or character == "I" or character == "O" or character == "U":
        character += character
        newString += character
    else:
        newString += character
print(newString)
