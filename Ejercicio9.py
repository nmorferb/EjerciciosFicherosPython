f = open("numeros.txt", "r")

lineas = f.readlines()
lista = []

for x in lineas:
    numero = int(x)
    lista.append(numero)

suma = sum(lista)
media = sum(lista) / len(lista)
maximo = max(lista)
minimo = min(lista)

print("La suma total es de: ", suma)
print("La media es de: ", media)
print("El máximo es: ", maximo)
print("El mínimo es: ", minimo)