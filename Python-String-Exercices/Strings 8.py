#Convertir todas las letras a mayúsculas o minúsculas usando ciclos y sumas de caracteres (sin usar los métodos upper() o lower()).
sentence = str(input("Enter a string and make it all uppercase or lowercase: "))
order = int(input("Do you want to make it all upper or lowercase?\nEnter 1 for lowercase:\nEnter 2 for uppercase:"))
upperCases = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"
lowerCases = "abcdefghijklmnñopqrstuvwxyz"
match order:
    case 1:
        print("Here is the new string: ",end="")
        for char in sentence:
            if char in upperCases:
                position = upperCases.index(char)
                print(lowerCases[position],end="")
            else:
                print(char,end="")
    case 2:
        print("Here is the new string: ",end="")
        for char in sentence:
            if char in lowerCases:
                position = lowerCases.index(char)
                print(upperCases[position],end="")
            else:
                print(char,end="")
    case _:
        print("You shold have thought better than to mess with my program >:(")