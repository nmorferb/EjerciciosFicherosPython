f = open("nombres.txt", "r")

texto = f.read()

palabras = texto.split()

longitud = len(palabras)

print("El fichero tiene " , longitud, " palabras")

f.close()