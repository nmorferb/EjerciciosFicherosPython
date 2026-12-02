alumnos = 0
notas = 0.0

with open("notas.txt", "r") as f:
    for linea in f:
        partes = linea.strip().split(";")
        nombre = partes[0]
        nota = float(partes[1])
        
        alumnos += 1
        notas += nota
        
        estado = "Aprobado" if nota >= 5 else "Suspenso"
        print(f"{nombre}: {nota} -> {estado}")

with open("resumen.txt", "w", encoding="utf-8") as f2:
    f2.write(f"Media de la clase: {notas / alumnos:.2f}\n")
