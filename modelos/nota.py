# ============================================================
# CLASE 7: NOTA
# Administra las calificaciones de los estudiantes.
# ============================================================

from modelos.curso import Curso
from modelos.estudiante import Estudiante
from modelos.periodo import PERIODO_INICIAL, validar_periodo


class Nota:

    def __init__(
        self,
        estudiante,
        curso,
        calificacion,
        periodo=PERIODO_INICIAL
    ):

        if not isinstance(estudiante, Estudiante) or not isinstance(curso, Curso):
            raise ValueError("La nota requiere un estudiante y un curso validos.")
        self.__estudiante = estudiante
        self.__curso = curso
        self.__periodo = validar_periodo(periodo)

        self.actualizar_calificacion(calificacion)

    # Devuelve el estudiante.
    @property
    def estudiante(self):
        return self.__estudiante

    # Devuelve el curso.
    @property
    def curso(self):
        return self.__curso

    @property
    def periodo(self):
        return self.__periodo

    # Devuelve la calificacion.
    @property
    def calificacion(self):
        return self.__calificacion

    # Valida y actualiza la calificacion.
    def actualizar_calificacion(self, valor):

        if not isinstance(valor, (int, float)):
            raise ValueError("La nota debe ser numerica.")

        if isinstance(valor, bool):
            raise ValueError("La nota debe ser numerica.")

        if not 0 <= valor <= 20:
            raise ValueError("La nota debe estar entre 0 y 20.")

        self.__calificacion = valor

    # Determina si el estudiante aprobo.
    def esta_aprobado(self):

        return self.__calificacion >= 11

    # Devuelve el resultado academico.
    def resultado(self):

        if self.esta_aprobado():
            return "APROBADO"

        return "DESAPROBADO"

    # Muestra la informacion de la nota.
    def mostrar_informacion(self):

        print("\n========== NOTA ==========")
        print("Estudiante:", self.__estudiante.nombre_completo())
        print("Codigo:", self.__estudiante.codigo)
        print("Curso:", self.__curso.nombre)
        print("Periodo:", self.__periodo)
        print("Calificacion:", self.__calificacion)
        print("Resultado:", self.resultado())
