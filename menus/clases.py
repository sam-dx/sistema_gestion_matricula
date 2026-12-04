"""Menu de clases."""

from menus.comun import ejecutar_opcion, mostrar_registro, mostrar_registros


def menu_clases(sistema):

    while True:

        print("\n========== MENU CLASES ==========")
        print("1. Registrar clase")
        print("2. Buscar clase")
        print("3. Listar clases")
        print("4. Consultar vacantes")
        print("5. Listar estudiantes de una clase")
        print("0. Regresar")

        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            ejecutar_opcion(registrar_clase, sistema)

        elif opcion == "2":
            ejecutar_opcion(buscar_clase, sistema)

        elif opcion == "3":
            ejecutar_opcion(listar_clases, sistema)

        elif opcion == "4":
            ejecutar_opcion(consultar_vacantes, sistema)

        elif opcion == "5":
            ejecutar_opcion(listar_estudiantes_clase, sistema)

        elif opcion == "0":
            break

        else:
            print("Opcion incorrecta.")


def registrar_clase(sistema):
    print("\n===== REGISTRAR CLASE =====")
    codigo = input("Codigo de la clase: ").strip()
    sistema.validar_codigo_clase(codigo)
    codigo_curso = input("Codigo del curso: ").strip()
    if sistema.buscar_curso(codigo_curso) is None:
        print("El curso no existe.")
        return
    codigo_docente = input("Codigo del docente: ").strip()
    sistema.obtener_docente_activo(codigo_docente)
    capacidad = int(input("Capacidad de estudiantes: "))
    horario = input("Horario: ").strip()
    aula = input("Aula: ").strip()
    sistema.registrar_clase(codigo, codigo_curso, codigo_docente, capacidad, horario, aula)
    print("Clase registrada correctamente.")


def listar_clases(sistema):
    print("\n===== LISTA DE CLASES =====")
    mostrar_registros(sistema.listar_clases(), "No existen clases registradas.")


def buscar_clase(sistema):
    codigo = input("Codigo de la clase: ").strip()
    mostrar_registro(sistema.buscar_clase(codigo), "Clase no encontrada.")


def consultar_vacantes(sistema):
    codigo = input("Codigo de la clase: ").strip()
    clase = sistema.buscar_clase(codigo)
    if clase is None:
        print("Clase no encontrada.")
        return
    print("Curso:", clase.curso.nombre)
    print("Capacidad:", clase.capacidad)
    print("Vacantes disponibles:", clase.vacantes_disponibles())


def listar_estudiantes_clase(sistema):
    codigo = input("Codigo de la clase: ").strip()
    clase = sistema.buscar_clase(codigo)
    if clase is None:
        print("Clase no encontrada.")
        return
    print("\n===== ESTUDIANTES DE LA CLASE =====")
    estudiantes = clase.estudiantes
    if not estudiantes:
        print("La clase no tiene estudiantes.")
    for estudiante in estudiantes:
        print(estudiante.codigo, "-", estudiante.nombre_completo())
