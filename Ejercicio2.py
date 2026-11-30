f = open("nombres.txt", "w")

for x in range(5):
    nombre = input("Introduce un nombre: ")
    f.write(nombre + "\n")

f.close()