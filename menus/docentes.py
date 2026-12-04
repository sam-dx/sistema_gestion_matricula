"""Menu de docentes."""

from menus.comun import ejecutar_opcion, mostrar_registro, mostrar_registros


def menu_docentes(sistema):

    while True:

        print("\n========== MENU DOCENTES ==========")
        print("1. Registrar docente")
        print("2. Buscar docente")
        print("3. Listar docentes")
        print("4. Cambiar estado del docente")
        print("0. Regresar")

        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            ejecutar_opcion(registrar_docente, sistema)

        elif opcion == "2":
            ejecutar_opcion(buscar_docente, sistema)

        elif opcion == "3":
            ejecutar_opcion(listar_docentes, sistema)

        elif opcion == "4":
            ejecutar_opcion(cambiar_estado_docente, sistema)

        elif opcion == "0":
            break

        else:
            print("Opcion incorrecta.")


def registrar_docente(sistema):
    print("\n===== REGISTRAR DOCENTE =====")
    dni = input("DNI: ").strip()
    codigo = input("Codigo del docente: ").strip()
    sistema.validar_alta_docente(dni, codigo)
    nombres = input("Nombres: ").strip()
    apellidos = input("Apellidos: ").strip()
    correo = input("Correo: ").strip()
    telefono = input("Telefono: ").strip()
    especialidad = input("Especialidad: ").strip()
    sistema.registrar_docente(dni, codigo, nombres, apellidos, correo, telefono, especialidad)
    print("Docente registrado correctamente.")


def listar_docentes(sistema):
    print("\n===== LISTA DE DOCENTES =====")
    mostrar_registros(sistema.listar_docentes(), "No hay docentes registrados.")


def buscar_docente(sistema):
    codigo = input("Codigo del docente: ").strip()
    mostrar_registro(sistema.buscar_docente(codigo), "Docente no encontrado.")


def cambiar_estado_docente(sistema):
    codigo = input("Codigo del docente: ").strip()
    if sistema.buscar_docente(codigo) is None:
        print("Docente no encontrado.")
        return
    print("1. ACTIVAR")
    print("2. DESACTIVAR")
    opcion = input("Seleccione una opcion: ").strip()
    if opcion == "1":
        sistema.cambiar_estado_docente(codigo, "ACTIVO")
        print("Docente activado.")
    elif opcion == "2":
        sistema.cambiar_estado_docente(codigo, "INACTIVO")
        print("Docente desactivado.")
    else:
        print("Opcion incorrecta.")
