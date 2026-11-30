f = open("nombres.txt", "r")
contador = 0

for x in f:
    contador += 1

print("El archivo tiene un total de: ", contador, " líneas")
f.close()