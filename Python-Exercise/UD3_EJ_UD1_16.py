print("Introduce un nnúmero entre 0 y 99999 para saber cuantas cifras tiene")
num = input()
numOriginal = num
cifras = 1
if num>=0 and num<=99999:
    while num/10>1:
        cifras+=1
        num/=10
    print(f"El numero {numOriginal} tiene {cifras} cifra/cifras")
else:
    ("No has introducido un número válido")


