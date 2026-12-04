"""Menu de pagos."""

from menus.comun import ejecutar_opcion, mostrar_registros
from menus.reportes import reporte_ingresos


def menu_pagos(sistema):

    while True:

        print("\n========== MENU PAGOS ==========")
        print("1. Registrar pago")
        print("2. Confirmar pago")
        print("3. Listar pagos")
        print("4. Consultar deuda")
        print("5. Reporte de ingresos")
        print("0. Regresar")

        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            ejecutar_opcion(registrar_pago, sistema)

        elif opcion == "2":
            ejecutar_opcion(confirmar_pago, sistema)

        elif opcion == "3":
            ejecutar_opcion(listar_pagos, sistema)

        elif opcion == "4":
            ejecutar_opcion(consultar_deuda, sistema)

        elif opcion == "5":
            ejecutar_opcion(reporte_ingresos, sistema)

        elif opcion == "0":
            break

        else:
            print("Opcion incorrecta.")


def registrar_pago(sistema):
    print("\n===== REGISTRAR PAGO =====")
    codigo = input("Codigo del estudiante: ").strip()
    if sistema.buscar_estudiante(codigo) is None:
        print("Estudiante no encontrado.")
        return
    concepto = input("Concepto del pago: ").strip()
    monto = float(input("Monto en soles: "))
    pago = sistema.registrar_pago(codigo, concepto, monto)
    print("Pago registrado.")
    print("Codigo de pago:", pago.codigo)


def confirmar_pago(sistema):
    codigo = input("Codigo de pago: ").strip()
    sistema.confirmar_pago(codigo)


def listar_pagos(sistema):
    print("\n===== LISTA DE PAGOS =====")
    mostrar_registros(sistema.listar_pagos(), "No hay pagos registrados.")


def consultar_deuda(sistema):
    codigo = input("Codigo del estudiante: ").strip()
    estudiante = sistema.buscar_estudiante(codigo)
    if estudiante is None:
        print("Estudiante no encontrado.")
        return
    print("Estudiante:", estudiante.nombre_completo())
    print("Deuda pendiente: S/.", format(sistema.consultar_deuda(codigo), ".2f"))
