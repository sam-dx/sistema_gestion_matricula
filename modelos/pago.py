# ============================================================
# CLASE 8: PAGO
# Registra los pagos administrativos.
# ============================================================
from datetime import datetime
from sys import float_info

from modelos.estudiante import Estudiante
from modelos.periodo import PERIODO_INICIAL, validar_periodo
from modelos.persona import texto_obligatorio


class Pago:

    def __init__(
        self,
        codigo,
        estudiante,
        concepto,
        monto,
        periodo=PERIODO_INICIAL,
        *, fecha=None, estado="PENDIENTE"
    ):

        self.__codigo = texto_obligatorio(codigo, "Codigo del pago")
        if not isinstance(estudiante, Estudiante):
            raise ValueError("El pago requiere un estudiante valido.")
        if type(monto) not in (int, float) or not 0 < monto <= float_info.max:
            raise ValueError("El monto debe ser un numero finito mayor que cero.")
        self.__estudiante = estudiante
        self.__concepto = texto_obligatorio(concepto, "Concepto del pago")
        self.__monto = monto
        self.__periodo = validar_periodo(periodo)
        if fecha is not None and not isinstance(fecha, datetime):
            raise ValueError("Fecha de pago no valida.")
        if estado not in ("PENDIENTE", "PAGADO"):
            raise ValueError("Estado de pago no valido.")
        self.__fecha = fecha if fecha is not None else datetime.now()
        self.__estado = estado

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

    @property
    def concepto(self):
        return self.__concepto

    @property
    def periodo(self):
        return self.__periodo

    @property
    def fecha(self):
        return self.__fecha

    # Devuelve el estado.
    @property
    def estado(self):
        return self.__estado

    # Confirma el pago registrado.
    def confirmar_pago(self):

        if self.__estado == "PAGADO":
            print("El pago ya fue confirmado.")
            return

        self.__estado = "PAGADO"

        print("Pago registrado correctamente.")

    # Muestra los datos del pago.
    def mostrar_informacion(self):

        print("\n========== PAGO ==========")
        print("Codigo:", self.__codigo)
        print("Estudiante:", self.__estudiante.nombre_completo())
        print("Concepto:", self.__concepto)
        print("Periodo:", self.__periodo)
        print("Monto: S/.", format(self.__monto, ".2f"))
        print("Fecha:", self.__fecha.strftime("%d/%m/%Y"))
        print("Estado:", self.__estado)
