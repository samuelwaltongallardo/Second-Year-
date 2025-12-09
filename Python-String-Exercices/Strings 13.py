#Leer una cadena y eliminar todos los espacios, construyendo una cadena continua.
string = input("Enter 1 or more words so you can eliminate the spaces: ")
newString = ""
for character in string:
    if character == " ":
        noEspace = ""
        newString += noEspace
    else:
        newString += character
print(newString)

