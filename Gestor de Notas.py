notas = [] 

try:
    with open("notas.txt","r") as archivo:
        notas = archivo.readlines()
except FileNotFoundError:
    notas = []

from datetime import datetime  


def mostrar_menu():
    print("Gestor de Notas de Osiris")
    print("1. Ver todas las notas guardadas")
    print("2. Agregar nota")
    print("3. Quitar nota")
    print("4. Buscar nota por palabra clave")
    print("5. Salir")

def ver_notas():
    if not notas:
        print("No hay notas por mostrar")
    else:
        print ("Notas guardadas")
        for i, nota in enumerate(notas, 1): #i=index, enumerate = enumerar
            print(f"{i}. {nota.strip()}")

def agregar_nota():
    global notas

    texto = input("Escribe la nota: ")
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M")
    nota_completa = f'{fecha} - {texto}\n'

    notas.append(nota_completa)

    with open("notas.txt","a") as archivo:
        archivo.write(nota_completa)
    print("Nota agregada")

def borrar_nota():
    ver_notas()

    try:
        cantidad = int(input("Indica el número de nota que quieres borrar: "))
        if 1 <= cantidad <= len(notas) :
            nota_a_borrar = notas.pop(cantidad -1)
            print(f'La nota "{nota_a_borrar.strip()}" ha sido eliminada exitosamente.')
            
    
            with open ("notas.txt", "w") as archivo:
                archivo.writelines(notas)

        else:
            print(f'La nota {cantidad} no existe. Intentalo de nuevo.')
    except ValueError:
        print("Error. Por favor, ingresa solo números")

def buscar_nota():
    palabra_clave = input("Escribe una palabra clave de la nota a buscar: ").lower()
    encontradas = False

    print("\nResultados de búsqueda:")
    for i, nota in enumerate(notas, 1):
        if palabra_clave in nota.lower():
            print(f"{i}. {nota.strip()}")
            encontradas = True

    if not encontradas:
        print("No se encontró ninguna nota con esa palabra clave.")


while True:
    mostrar_menu()
    opcion = input("Elige una opción (1-5):")

    if opcion == "1":
        ver_notas()
        pass
    
    elif opcion =="2":
        agregar_nota()
        pass

    elif opcion == "3":
        borrar_nota()
        pass
    
    elif opcion =="4":
        buscar_nota()
        pass
    
    elif opcion =="5":
        print("Nos vemos, Osiris")
        break
    else:
        print("Opción no válida. Introduce el número correcto")