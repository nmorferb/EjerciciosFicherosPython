f = open("nombres.txt", "r")
contador = 1

for x in f:
    print(contador, x)
    contador += 1

f.close()