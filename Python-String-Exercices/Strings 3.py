#Contar cuántas veces aparece un carácter dado en una cadena usando for y un contador.

word = input("Count how many times a character are in a word: ")
character = input("Enter the character: ")
iterator = 0
for i in word:
    if word[i] == character:
        iterator+=1
print(f"The character appears {iterator} times")


