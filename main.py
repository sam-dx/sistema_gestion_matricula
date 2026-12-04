"""Punto de entrada del sistema de matricula universitaria."""

from menus.clases import menu_clases
from menus.comun import ejecutar_opcion
from menus.cursos import menu_cursos
from menus.docentes import menu_docentes
from menus.estudiantes import menu_estudiantes
from menus.matriculas import menu_matriculas
from menus.notas import menu_notas
from menus.pagos import menu_pagos
from menus.reportes import menu_reportes
from sistema_matricula import SistemaMatricula


def cambiar_periodo(sistema):
    nuevo_periodo = input("Ingrese el nuevo periodo academico (AAAA-I o AAAA-II): ")
    sistema.cambiar_periodo(nuevo_periodo)
    print("Periodo academico actualizado.")


def menu_principal(sistema):
    opciones = {
        "1": menu_estudiantes,
        "2": menu_docentes,
        "3": menu_cursos,
        "4": menu_clases,
        "5": menu_matriculas,
        "6": menu_notas,
        "7": menu_pagos,
        "8": menu_reportes,
        "9": cambiar_periodo,
    }

    while True:
        print("\n==============================================")
        print("     SISTEMA DE MATRICULA UNIVERSITARIA")
        print("     ESCUELA PROFESIONAL DE INGENIERIA")
        print("==============================================")
        print("Periodo academico:", sistema.periodo)

        print("\n1. Gestion de estudiantes")
        print("2. Gestion de docentes")
        print("3. Gestion de cursos")
        print("4. Gestion de clases")
        print("5. Gestion de matriculas")
        print("6. Gestion de notas")
        print("7. Gestion de pagos")
        print("8. Reportes")
        print("9. Cambiar periodo academico")
        print("0. Salir")

        opcion = input("\nSeleccione una opcion: ").strip()
        if opcion == "0":
            print("\nCerrando el sistema de matricula...")
            print("Gracias por utilizar el programa.")
            return

        operacion = opciones.get(opcion)
        if operacion is None:
            print("Opcion incorrecta. Intente nuevamente.")
        else:
            ejecutar_opcion(operacion, sistema)


def main():
    try:
        sistema = SistemaMatricula("data/datos.json")
    except (OSError, ValueError) as error:
        print("No se pudo cargar el sistema:", error)
        return 1
    try:
        menu_principal(sistema)
    except (EOFError, KeyboardInterrupt):
        print("\nEntrada interrumpida. Cerrando el sistema de matricula.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
