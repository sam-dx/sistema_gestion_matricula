"""Menu de reportes."""

from menus.comun import ejecutar_opcion


def menu_reportes(sistema):

    while True:

        print("\n========== MENU REPORTES ==========")
        print("1. Reporte general")
        print("2. Reporte de vacantes")
        print("3. Reporte de aprobados")
        print("4. Reporte de desaprobados")
        print("5. Reporte de ingresos")
        print("0. Regresar")

        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            ejecutar_opcion(reporte_general, sistema)

        elif opcion == "2":
            ejecutar_opcion(reporte_vacantes, sistema)

        elif opcion == "3":
            ejecutar_opcion(reporte_aprobados, sistema)

        elif opcion == "4":
            ejecutar_opcion(reporte_desaprobados, sistema)

        elif opcion == "5":
            ejecutar_opcion(reporte_ingresos, sistema)

        elif opcion == "0":
            break

        else:
            print("Opcion incorrecta.")


def reporte_general(sistema):
    print("\n========== REPORTE GENERAL ==========")
    for etiqueta, valor in sistema.resumen_general().items():
        print(f"{etiqueta}:", valor)


def reporte_vacantes(sistema):
    print("\n========== REPORTE DE VACANTES ==========")
    clases = sistema.listar_clases()
    if not clases:
        print("No hay clases registradas.")
    for clase in clases:
        print("\nClase:", clase.codigo)
        print("Curso:", clase.curso.nombre)
        print("Capacidad:", clase.capacidad)
        print("Ocupadas:", len(clase.estudiantes))
        print("Disponibles:", clase.vacantes_disponibles())


def reporte_aprobados(sistema):
    print("\n========== ESTUDIANTES APROBADOS ==========")
    mostrar_resultados(sistema.listar_notas(), aprobados=True)


def reporte_desaprobados(sistema):
    print("\n========== ESTUDIANTES DESAPROBADOS ==========")
    mostrar_resultados(sistema.listar_notas(), aprobados=False)


def mostrar_resultados(notas, aprobados):
    if not notas:
        print("No existen notas registradas.")
    for nota in notas:
        if nota.esta_aprobado() == aprobados:
            print(
                nota.estudiante.codigo, "-", nota.estudiante.nombre_completo(),
                "-", nota.curso.nombre, "-", nota.calificacion,
            )


def reporte_ingresos(sistema):
    print("\n========== REPORTE DE INGRESOS ==========")
    ingresos, pendientes = sistema.calcular_ingresos()
    print("Ingresos registrados: S/.", format(ingresos, ".2f"))
    print("Pagos pendientes: S/.", format(pendientes, ".2f"))
