f = open("nombres.txt", "a")

nombre = input("Introduce el nombre que quieras añadir: ")
f.write("\n" + nombre)