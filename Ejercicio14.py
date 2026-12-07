import csv

fichero = open("alumnos.csv")
contenido = csv.reader(fichero)
datos = list(contenido)
fichero.close()

print(datos)