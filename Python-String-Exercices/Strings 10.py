#Leer una cadena y contar cuántos caracteres son letras mayúsculas.
sentence = input("Enter a sentence to know how many upper cases are in it:")
iterator = 0
for char in sentence:
    if char == char.upper():
        iterator+=1
print(f"There are {iterator} upper cases in the string")