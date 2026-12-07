import csv

fichero = open("alumnos.csv")
contenido = csv.reader(fichero)
datos = list(contenido)
fichero.close()

ciudad = input("Introduce una ciudad: ")
salida = open("filtrados.csv", "w")
escritor = csv.writer(salida)
contador = 0

for filas in datos[1:]:
    if filas[2] == ciudad:
        print(filas)
        escritor.writerow(filas)
        contador += 1

salida.close()

print("Alumnos encontrados:", contador)