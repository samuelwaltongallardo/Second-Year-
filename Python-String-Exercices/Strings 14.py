#Leer una cadena y contar cuántos caracteres numéricos ('0' a '9') contiene.
string = input("Enter a string so you can know how many numbers are in: ")
iterator = 0
for character in string:
    if character.isdigit() == True:
        iterator+=1
print(f"There are {iterator} numbers in the string.")
