alturaTotal = 9
altura = alturaTotal//2 + 1
for i in range(altura-1):
    for j in range(altura):
        if (j == 0 or j == i) and (i != 0):
            print("*", end="")
        else:
            print(" ", end="")
    print()