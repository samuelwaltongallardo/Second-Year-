#Dada una cadena, construir una nueva cadena donde cada vocal se reemplaza por un asterisco '*'.
#There are multiple ways to do this
string = input("Enter a string to replace the vowels for *: ")
newString = string.replace("a","*").replace("e","*").replace("i","*").replace("o","*").replace("u","*")
print(newString)

newString = ""
for character in string:
    if character == "a":
        newString += "*"
    elif character == "e":
        newString += "*"
    elif character == "i":
        newString += "*"
    elif character == "o":
        newString += "*"
    elif character == "u":
        newString += "*"
    else:
        newString+=character
print(newString)


