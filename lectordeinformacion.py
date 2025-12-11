import os

def crear_archivo(nombre_archivo):
    if os.path.exists(nombre_archivo):
        print("\nEl archivo ya existe.\n")
        return

    with open(nombre_archivo, "w") as archivo:
        archivo.write("NOMBRE: \n")
        archivo.write("MATRICULA: \n")
        archivo.write("CORREO: \n")
        archivo.write("TELEFONO: \n")
    print("\nArchivo creado correctamente.\n")

def guardar_registros(nombre_archivo):
    if not os.path.exists(nombre_archivo):
        print("\nPrimero debe crear el archivo.\n")
        return

    nombre = input("Ingrese el nombre: ")
    matricula = input("Ingrese la matrícula: ")
    correo = input("Ingrese el correo: ")
    telefono = input("Ingrese el teléfono: ")

    with open(nombre_archivo, "w") as archivo:
        archivo.write(f"NOMBRE: {nombre}\n")
        archivo.write(f"MATRICULA: {matricula}\n")
        archivo.write(f"CORREO: {correo}\n")
        archivo.write(f"TELEFONO: {telefono}\n")

    print("\nRegistros guardados correctamente.\n")

def leer_archivo(nombre_archivo):
    if not os.path.exists(nombre_archivo):
        print("\nEl archivo no existe.\n")
        return

    print("\n--- CONTENIDO DEL ARCHIVO ---")
    with open(nombre_archivo, "r") as archivo:
        print(archivo.read())

def actualizar_nombre(nombre_archivo):
    if not os.path.exists(nombre_archivo):
        print("\nEl archivo no existe.\n")
        return

    nombre_viejo = input("Ingrese el nombre que desea actualizar: ")
    nombre_nuevo = input("Ingrese el nuevo nombre: ")

    with open(nombre_archivo, "r") as archivo:
        lineas = archivo.readlines()

    with open(nombre_archivo, "w") as archivo:
        for linea in lineas:
            if linea.startswith("NOMBRE:"):
                nombre_actual = linea.replace("NOMBRE:", "").strip()

                if nombre_actual == nombre_viejo:
                    archivo.write(f"NOMBRE: {nombre_nuevo}\n")
                else:
                    archivo.write(linea)
            else:
                archivo.write(linea)

    print("\nNombre actualizado correctamente.\n")

def menu():
    archivo = "registro.txt"
    opcion = ""

    while opcion != "5":
        print("\n-- MENU DE REGISTRO --")
        print("1. *Crear archivo*")
        print("2. *Guardar registros*")
        print("3. *Leer archivo*")
        print("4. *Actualizar nombre*")
        print("5. *Cerrar*")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            crear_archivo(archivo)
        elif opcion == "2":
            guardar_registros(archivo)
        elif opcion == "3":
            leer_archivo(archivo)
        elif opcion == "4":
            actualizar_nombre(archivo)
        elif opcion == "5":
            print("\nCerrando programa...\n")
        else:
            print("\nOpción inválida. Intente de nuevo.\n")

menu()
