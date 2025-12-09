#Construir manualmente una nueva cadena añadiendo un carácter a la vez (ejemplo: filtrar caracteres o construir cadenas invertidas).

word = input("Let's try to see if the word can be read the other way around: ")
characters = 0
for i in range (0,len(word)):
    print(word[(len(word)-i-1)],end="")
