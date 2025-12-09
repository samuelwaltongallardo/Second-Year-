#Leer una cadena y construir una nueva cadena con los caracteres en orden inverso.

string = input("Enter a string so you print it backwards")
newString = ""
for iterator in range (0,len(string)):
    newString += string[len(string)-iterator-1]
print(newString)
