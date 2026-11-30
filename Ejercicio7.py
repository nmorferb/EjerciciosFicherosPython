nombre = input("Introduce la palabra que quieres buscar: ")

f = open("nombres.txt", "r")
contador = 0
numLinea = 0
lista = []

for x in f:
    numLinea += 1
    if x.strip() == nombre:
        contador += 1
        lista.append(numLinea)

print("La palabra aparece: ", contador, " veces")
print("Aparece en las líneas: ", lista)