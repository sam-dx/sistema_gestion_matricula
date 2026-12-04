"""Operaciones de presentacion compartidas por los menus."""


def ejecutar_opcion(operacion, sistema):
    try:
        operacion(sistema)
    except ValueError as error:
        print("Error:", error)
    except OSError as error:
        print("No se pudieron guardar los cambios. Siguen en memoria:", error)


def mostrar_registro(registro, mensaje_vacio):
    if registro is None:
        print(mensaje_vacio)
    else:
        registro.mostrar_informacion()


def mostrar_registros(registros, mensaje_vacio):
    if not registros:
        print(mensaje_vacio)
    for registro in registros:
        registro.mostrar_informacion()
