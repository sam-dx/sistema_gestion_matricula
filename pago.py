# ============================================================
# CLASE 8: PAGO
# Registra los pagos administrativos.
# ============================================================
from datetime import datetime
class Pago:

    def __init__(
        self,
        codigo,
        estudiante,
        concepto,
        monto
    ):

        self.__codigo = codigo
        self.__estudiante = estudiante
        self.__concepto = concepto
        self.__monto = monto
        self.__fecha = datetime.now()
        self.__estado = "PENDIENTE"

        if monto <= 0:
            raise ValueError("El monto debe ser mayor que cero.")

    # Devuelve el codigo del pago.
    @property
    def codigo(self):
        return self.__codigo

    # Devuelve el estudiante.
    @property
    def estudiante(self):
        return self.__estudiante

    # Devuelve el monto.
    @property
    def monto(self):
        return self.__monto

    # Devuelve el estado.
    @property
    def estado(self):
        return self.__estado

    # Confirma el pago registrado.
    def confirmar_pago(self):

        self.__estado = "PAGADO"

        print("Pago registrado correctamente.")

    # Muestra los datos del pago.
    def mostrar_informacion(self):

        print("\n========== PAGO ==========")
        print("Codigo:", self.__codigo)
        print("Estudiante:", self.__estudiante.nombre_completo())
        print("Concepto:", self.__concepto)
        print("Monto: S/.", format(self.__monto, ".2f"))
        print("Fecha:", self.__fecha.strftime("%d/%m/%Y"))
        print("Estado:", self.__estado)