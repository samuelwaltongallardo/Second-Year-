import math

altura = 8
nuevaAltura = altura * 3

def cuadradoRelleno():
            print("* * *", end="")
def cuadradoVacio():
            print("     ", end="")
for i in range(altura):
    for k in range(3):
        for j in range(altura):
            if (i + j) % 2 == 0:
                cuadradoVacio()
            else:
                cuadradoRelleno()
        print() 


