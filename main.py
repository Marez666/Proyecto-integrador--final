from utilidades import (
    agregar_contacto,
    eliminar_contacto,
    buscar_contacto,
    editar_contacto,
    lista,
    contactos,
)


def mostrar_menu():
    print("\nAgenda de contactos")
    print("-------------------")
    print("1. Agregar contacto")
    print("2. Eliminar contacto")
    print("3. Buscar contacto")
    print("4. Editar contacto")
    print("5. Listar contactos")
    print("6. Salir")
    print("-------------------")


def mostrar_contactos(lista_contactos):
    if not lista_contactos:
        print("No se encontraron contactos.")
    for c in lista_contactos:
        print(c)


def main():
    while True:
        mostrar_menu()
        print(f"Contactos en la agenda: {len(contactos)}")
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            nombre = input("Ingrese el nombre: ").strip()
            telefono = input("Ingrese el teléfono: ").strip()
            correo = input("Ingrese el correo: ").strip()
            ok, mensaje = agregar_contacto(nombre, telefono, correo)
            print(mensaje)

        elif opcion == "2":
            nombre = input("Ingrese el nombre del contacto a eliminar: ").strip()
            if eliminar_contacto(nombre):
                print("Contacto eliminado")
            else:
                print("Contacto no encontrado")

        elif opcion == "3":
            texto = input("Ingrese el nombre (o parte del nombre) a buscar: ").strip()
            mostrar_contactos(buscar_contacto(texto))

        elif opcion == "4":
            nombre = input("Ingrese el nombre del contacto a editar: ").strip()
            telefono = input("Nuevo teléfono (Enter para dejarlo igual): ").strip()
            correo = input("Nuevo correo (Enter para dejarlo igual): ").strip()
            ok, mensaje = editar_contacto(nombre, telefono, correo)
            print(mensaje)

        elif opcion == "5":
            mostrar_contactos(lista())

        elif opcion == "6":
            print("¡Hasta luego!")
            break

        else:
            print("Opción inválida")


if __name__ == "__main__":
    main()
