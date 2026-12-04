"""Menu de notas."""

from menus.comun import ejecutar_opcion, mostrar_registros
from menus.reportes import reporte_aprobados, reporte_desaprobados


def menu_notas(sistema):

    while True:

        print("\n========== MENU NOTAS ==========")
        print("1. Registrar nota")
        print("2. Listar notas")
        print("3. Consultar notas de estudiante")
        print("4. Modificar nota")
        print("5. Calcular promedio")
        print("6. Reporte de aprobados")
        print("7. Reporte de desaprobados")
        print("0. Regresar")

        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            ejecutar_opcion(registrar_nota, sistema)

        elif opcion == "2":
            ejecutar_opcion(listar_notas, sistema)

        elif opcion == "3":
            ejecutar_opcion(consultar_notas_estudiante, sistema)

        elif opcion == "4":
            ejecutar_opcion(modificar_nota, sistema)

        elif opcion == "5":
            ejecutar_opcion(calcular_promedio_estudiante, sistema)

        elif opcion == "6":
            ejecutar_opcion(reporte_aprobados, sistema)

        elif opcion == "7":
            ejecutar_opcion(reporte_desaprobados, sistema)

        elif opcion == "0":
            break

        else:
            print("Opcion incorrecta.")


def registrar_nota(sistema):
    print("\n===== REGISTRAR NOTA =====")
    codigo_estudiante = input("Codigo del estudiante: ").strip()
    if sistema.buscar_estudiante(codigo_estudiante) is None:
        print("Estudiante no encontrado.")
        return
    codigo_curso = input("Codigo del curso: ").strip()
    sistema.validar_alta_nota(codigo_estudiante, codigo_curso)
    calificacion = float(input("Calificacion de 0 a 20: "))
    sistema.registrar_nota(codigo_estudiante, codigo_curso, calificacion)
    print("Nota registrada correctamente.")


def listar_notas(sistema):
    print("\n===== REGISTRO DE NOTAS =====")
    mostrar_registros(sistema.listar_notas(), "No hay notas registradas.")


def consultar_notas_estudiante(sistema):
    codigo = input("Codigo del estudiante: ").strip()
    mostrar_registros(
        sistema.consultar_notas_estudiante(codigo),
        "No se encontraron notas para el estudiante.",
    )


def modificar_nota(sistema):
    codigo_estudiante = input("Codigo del estudiante: ").strip()
    codigo_curso = input("Codigo del curso: ").strip()
    if sistema.buscar_nota(codigo_estudiante, codigo_curso) is None:
        print("No se encontro la nota solicitada.")
        return
    calificacion = float(input("Ingrese la nueva calificacion: "))
    sistema.modificar_nota(codigo_estudiante, codigo_curso, calificacion)
    print("Nota actualizada correctamente.")


def calcular_promedio_estudiante(sistema):
    codigo = input("Codigo del estudiante: ").strip()
    estudiante = sistema.buscar_estudiante(codigo)
    if estudiante is None:
        print("Estudiante no encontrado.")
        return
    promedio, cantidad = sistema.calcular_promedio_estudiante(codigo)
    if promedio is None:
        print("El estudiante no tiene notas registradas.")
        return
    print("Estudiante:", estudiante.nombre_completo())
    print("Cantidad de notas:", cantidad)
    print("Promedio:", round(promedio, 2))
    print("Resultado general: APROBADO" if promedio >= 11 else "Resultado general: DESAPROBADO")
