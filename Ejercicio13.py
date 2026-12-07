nombre = input("Introduce el nombre de un fichero: ")

try:
    with open(nombre, "r") as fichero:
        contenido = fichero.read()
        print(contenido)
except FileNotFoundError:
    print("El fichero no existe")