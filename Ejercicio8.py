r = open("nombres.txt", "r")
e = open("destino.txt", "w")

texto = r.read()
mayusculas = texto.upper()

e.write(mayusculas)