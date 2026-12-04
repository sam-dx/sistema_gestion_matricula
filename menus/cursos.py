"""Menu de cursos."""

from menus.comun import ejecutar_opcion, mostrar_registro, mostrar_registros


def menu_cursos(sistema):

    while True:

        print("\n========== MENU CURSOS ==========")
        print("1. Registrar curso")
        print("2. Buscar curso")
        print("3. Listar cursos")
        print("4. Eliminar curso")
        print("0. Regresar")

        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            ejecutar_opcion(registrar_curso, sistema)

        elif opcion == "2":
            ejecutar_opcion(buscar_curso, sistema)

        elif opcion == "3":
            ejecutar_opcion(listar_cursos, sistema)

        elif opcion == "4":
            ejecutar_opcion(eliminar_curso, sistema)

        elif opcion == "0":
            break

        else:
            print("Opcion incorrecta.")


def registrar_curso(sistema):
    print("\n===== REGISTRAR CURSO =====")
    codigo = input("Codigo del curso: ").strip()
    sistema.validar_codigo_curso(codigo)
    nombre = input("Nombre del curso: ").strip()
    creditos = float(input("Numero de creditos: "))
    ciclo = int(input("Ciclo recomendado: "))
    sistema.registrar_curso(codigo, nombre, creditos, ciclo)
    print("Curso registrado correctamente.")


def listar_cursos(sistema):
    print("\n===== LISTA DE CURSOS =====")
    mostrar_registros(sistema.listar_cursos(), "No hay cursos registrados.")


def buscar_curso(sistema):
    codigo = input("Codigo del curso: ").strip()
    mostrar_registro(sistema.buscar_curso(codigo), "Curso no encontrado.")


def eliminar_curso(sistema):
    codigo = input("Codigo del curso: ").strip()
    sistema.eliminar_curso(codigo)
    print("Curso eliminado correctamente.")
