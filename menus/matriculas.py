"""Menu de matriculas."""

from menus.comun import ejecutar_opcion, mostrar_registro, mostrar_registros


def menu_matriculas(sistema):

    while True:

        print("\n========== MENU MATRICULAS ==========")
        print("1. Registrar matricula")
        print("2. Buscar matricula")
        print("3. Listar matriculas")
        print("4. Anular matricula")
        print("5. Consultar historial del estudiante")
        print("0. Regresar")

        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            ejecutar_opcion(registrar_matricula, sistema)

        elif opcion == "2":
            ejecutar_opcion(buscar_matricula, sistema)

        elif opcion == "3":
            ejecutar_opcion(listar_matriculas, sistema)

        elif opcion == "4":
            ejecutar_opcion(anular_matricula, sistema)

        elif opcion == "5":
            ejecutar_opcion(consultar_matriculas_estudiante, sistema)

        elif opcion == "0":
            break

        else:
            print("Opcion incorrecta.")


def registrar_matricula(sistema):
    print("\n===== REGISTRAR MATRICULA =====")
    codigo_estudiante = input("Codigo del estudiante: ").strip()
    sistema.obtener_estudiante_activo(codigo_estudiante)
    codigo_clase = input("Codigo de la clase: ").strip()
    matricula = sistema.registrar_matricula(codigo_estudiante, codigo_clase)
    if matricula is not None:
        print("Matricula realizada correctamente.")
        print("Codigo de matricula:", matricula.codigo)


def listar_matriculas(sistema):
    print("\n===== LISTA DE MATRICULAS =====")
    mostrar_registros(sistema.listar_matriculas(), "No existen matriculas registradas.")


def buscar_matricula(sistema):
    codigo = input("Codigo de matricula: ").strip()
    mostrar_registro(sistema.buscar_matricula(codigo), "Matricula no encontrada.")


def anular_matricula(sistema):
    codigo = input("Codigo de matricula: ").strip()
    if sistema.anular_matricula(codigo):
        print("Matricula anulada correctamente.")


def consultar_matriculas_estudiante(sistema):
    codigo = input("Codigo del estudiante: ").strip()
    if sistema.buscar_estudiante(codigo) is None:
        print("Estudiante no encontrado.")
        return
    print("\n===== HISTORIAL DE MATRICULA =====")
    mostrar_registros(
        sistema.consultar_matriculas_estudiante(codigo),
        "El estudiante no tiene matriculas registradas.",
    )
