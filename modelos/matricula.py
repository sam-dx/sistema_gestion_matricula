# ============================================================
# CLASE 6: MATRICULA
# Registra la matricula de un estudiante en una clase.
# ============================================================
from datetime import datetime

from modelos.clase import Clase
from modelos.estudiante import Estudiante
from modelos.persona import texto_obligatorio


class Matricula:

    def __init__(
        self,
        codigo,
        estudiante,
        clase,
        periodo
    ):

        self.__codigo = texto_obligatorio(codigo, "Codigo de matricula")
        if not isinstance(estudiante, Estudiante) or not isinstance(clase, Clase):
            raise ValueError("La matricula requiere un estudiante y una clase validos.")
        self.__estudiante = estudiante
        self.__clase = clase
        self.__periodo = texto_obligatorio(periodo, "Periodo academico")
        self.__fecha = datetime.now()
        self.__estado = "PENDIENTE"

    # Devuelve el codigo de matricula.
    @property
    def codigo(self):
        return self.__codigo

    # Devuelve el estudiante.
    @property
    def estudiante(self):
        return self.__estudiante

    # Devuelve la clase.
    @property
    def clase(self):
        return self.__clase

    # Devuelve el periodo academico.
    @property
    def periodo(self):
        return self.__periodo

    # Devuelve el estado.
    @property
    def estado(self):
        return self.__estado

    # Cambia el estado de la matricula.
    def cambiar_estado(self, nuevo_estado):

        if nuevo_estado not in ("PENDIENTE", "ACTIVA", "ANULADA"):
            raise ValueError("Estado de matricula no valido.")

        if self.__estado == "PENDIENTE" and nuevo_estado == "ACTIVA":
            cambio_realizado = self.__clase.agregar_estudiante(self.__estudiante)
        elif self.__estado == "ACTIVA" and nuevo_estado == "ANULADA":
            cambio_realizado = self.__clase.retirar_estudiante(self.__estudiante.codigo)
        else:
            return False

        if cambio_realizado:
            self.__estado = nuevo_estado
        return cambio_realizado

    # Muestra la informacion de la matricula.
    def mostrar_informacion(self):

        print("\n========== MATRICULA ==========")
        print("Codigo:", self.__codigo)
        print("Estudiante:", self.__estudiante.nombre_completo())
        print("Codigo estudiante:", self.__estudiante.codigo)
        print("Curso:", self.__clase.curso.nombre)
        print("Clase:", self.__clase.codigo)
        print("Periodo:", self.__periodo)
        print("Fecha:", self.__fecha.strftime("%d/%m/%Y %H:%M"))
        print("Estado:", self.__estado)