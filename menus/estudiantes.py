"""Menu de estudiantes."""

from menus.comun import ejecutar_opcion, mostrar_registro, mostrar_registros


def menu_estudiantes(sistema):

    while True:

        print("\n========== MENU ESTUDIANTES ==========")
        print("1. Registrar estudiante")
        print("2. Buscar por codigo")
        print("3. Buscar por DNI")
        print("4. Listar estudiantes")
        print("5. Modificar estudiante")
        print("6. Eliminar estudiante")
        print("0. Regresar")

        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            ejecutar_opcion(registrar_estudiante, sistema)

        elif opcion == "2":
            ejecutar_opcion(buscar_estudiante, sistema)

        elif opcion == "3":
            ejecutar_opcion(buscar_estudiante_dni, sistema)

        elif opcion == "4":
            ejecutar_opcion(listar_estudiantes, sistema)

        elif opcion == "5":
            ejecutar_opcion(modificar_estudiante, sistema)

        elif opcion == "6":
            ejecutar_opcion(eliminar_estudiante, sistema)

        elif opcion == "0":
            break

        else:
            print("Opcion incorrecta.")


def registrar_estudiante(sistema):
    print("\n===== REGISTRAR ESTUDIANTE =====")
    dni = input("DNI: ").strip()
    codigo = input("Codigo universitario: ").strip()
    sistema.validar_alta_estudiante(dni, codigo)
    nombres = input("Nombres: ").strip()
    apellidos = input("Apellidos: ").strip()
    correo = input("Correo: ").strip()
    telefono = input("Telefono: ").strip()
    carrera = input("Carrera profesional: ").strip()
    try:
        ciclo = int(input("Ciclo academico: "))
    except ValueError:
        print("El ciclo debe ser un numero entero.")
        return
    sistema.registrar_estudiante(dni, codigo, nombres, apellidos, correo, telefono, carrera, ciclo)
    print("Estudiante registrado correctamente.")


def buscar_estudiante(sistema):
    codigo = input("Ingrese el codigo universitario: ").strip()
    mostrar_registro(sistema.buscar_estudiante(codigo), "Estudiante no encontrado.")


def buscar_estudiante_dni(sistema):
    dni = input("Ingrese el DNI: ").strip()
    mostrar_registro(sistema.buscar_estudiante_dni(dni), "No se encontro un estudiante con ese DNI.")


def listar_estudiantes(sistema):
    print("\n===== LISTA DE ESTUDIANTES =====")
    mostrar_registros(sistema.listar_estudiantes(), "No existen estudiantes registrados.")


def modificar_estudiante(sistema):
    codigo = input("Codigo del estudiante: ").strip()
    if sistema.buscar_estudiante(codigo) is None:
        print("Estudiante no encontrado.")
        return
    print("Deje vacio un campo para mantener su valor actual.")
    nombres = input("Nuevos nombres: ").strip()
    apellidos = input("Nuevos apellidos: ").strip()
    correo = input("Nuevo correo: ").strip()
    telefono = input("Nuevo telefono: ").strip()
    sistema.modificar_estudiante(codigo, nombres, apellidos, correo, telefono)
    print("Datos actualizados correctamente.")


def eliminar_estudiante(sistema):
    codigo = input("Codigo del estudiante: ").strip()
    sistema.eliminar_estudiante(codigo)
    print("Estudiante eliminado correctamente.")
