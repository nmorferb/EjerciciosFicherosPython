lineas = []
while True:
    print("1. Añadir contacto")
    print("2. Mostrar todos")
    print("3. Buscar contacto")

    opcion = input("Elige una opción: ")
    match opcion:
        case "1":
            contacto = input("Introduce un nombre: ")
            telefono = input("Introduce un número de teléfono: ")
            with open("agenda.txt", "a") as f:
                f.write(f"{contacto};,{telefono};\n")
        case "3":
            contacto = input("Introduce un nombre: ")
            with open("agenda.txt", "r", encoding="utf-8") as f:
                    for numero, linea in enumerate(f, start=1):
                        if contacto.casefold() in linea.casefold():
                            lineas.append(str(numero))
                            
            if lineas:
                print(f"El contacto «{contacto}» aparece en las líneas: {', '.join(lineas)}.")
            else:
                print(f"El contacto «{contacto}» no aparece.")
        case "2":
            with open("agenda.txt", "r", encoding="utf-8") as f:
                for linea in f:
                    print(linea.strip())