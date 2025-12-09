totalHeight = 7
height = totalHeight//2+1
for i in range(height):
    for j in range(height):
        if j == 0 or j == i:
            print("*", end="")
        else:
            print(" ", end="")
    for j in range(height):
        if j + i == height - 2 or j == height-2:
            print("*", end="")
        else:
            print(" ", end="")
    print()
for i in range(height-1):
    for j in range(height):
        if j == 0:
            print("*", end="")
        else:
            print(" ", end="")
    for j in range(height):
        if j == height-2:
            print("*", end="")
        else:
            print(" ", end="")
    print()

