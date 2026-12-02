f = open("numeros.txt", "r")
destino = open("destino10.txt", "w")

lineas = f.readlines()
lista = []

for x in lineas:
    numero = int(x)
    lista.append(numero)

for y in lista:
    if y % 2 == 0:
        destino.write(str(y) + "\n")

f.close()
destino.close()