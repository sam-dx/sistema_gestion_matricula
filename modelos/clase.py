# ============================================================
# CLASE 5: CLASE
# Representa un grupo de un curso universitario.
# ============================================================

from modelos.curso import Curso
from modelos.docente import Docente
from modelos.estudiante import Estudiante
from modelos.periodo import PERIODO_INICIAL, validar_periodo
from modelos.persona import texto_obligatorio


class Clase:

    def __init__(
        self,
        codigo,
        curso,
        docente,
        capacidad,
        horario,
        aula,
        periodo=PERIODO_INICIAL
    ):

        self.__codigo = texto_obligatorio(codigo, "Codigo de la clase")
        if not isinstance(curso, Curso):
            raise ValueError("La clase requiere un curso valido.")
        if not isinstance(docente, Docente) or docente.estado != "ACTIVO":
            raise ValueError("La clase requiere un docente activo.")
        if type(capacidad) is not int or capacidad <= 0:
            raise ValueError("La capacidad debe ser un entero mayor que cero.")
        self.__curso = curso
        self.__docente = docente
        self.__capacidad = capacidad
        self.__horario = texto_obligatorio(horario, "Horario")
        self.__aula = texto_obligatorio(aula, "Aula")
        self.__periodo = validar_periodo(periodo)
        self.__estudiantes = []

    # Devuelve el codigo de la clase.
    @property
    def codigo(self):
        return self.__codigo

    # Devuelve el curso asociado.
    @property
    def curso(self):
        return self.__curso

    # Devuelve el docente asignado.
    @property
    def docente(self):
        return self.__docente

    # Devuelve la capacidad.
    @property
    def capacidad(self):
        return self.__capacidad

    @property
    def periodo(self):
        return self.__periodo

    @property
    def horario(self):
        return self.__horario

    @property
    def aula(self):
        return self.__aula

    # Devuelve la lista de estudiantes.
    @property
    def estudiantes(self):
        return self.__estudiantes.copy()

    # Calcula las vacantes disponibles.
    def vacantes_disponibles(self):

        return self.__capacidad - len(self.__estudiantes)

    # Comprueba si existe una vacante.
    def tiene_vacantes(self):

        return self.vacantes_disponibles() > 0

    # Comprueba si un estudiante pertenece a la clase.
    def estudiante_matriculado(self, codigo_estudiante):

        for estudiante in self.__estudiantes:

            if estudiante.codigo == codigo_estudiante:
                return True

        return False

    # Incorpora un estudiante a la clase.
    def agregar_estudiante(self, estudiante, *, informar=True):

        if not isinstance(estudiante, Estudiante) or estudiante.estado != "ACTIVO":
            if informar:
                print("El estudiante no se encuentra activo.")
            return False

        if self.estudiante_matriculado(estudiante.codigo):
            if informar:
                print("El estudiante ya pertenece a esta clase.")
            return False

        if not self.tiene_vacantes():
            if informar:
                print("No hay vacantes en la clase", self.__codigo)
            return False

        self.__estudiantes.append(estudiante)

        if informar:
            print("Estudiante agregado correctamente.")

        return True

    # Retira un estudiante de la clase.
    def retirar_estudiante(self, codigo_estudiante):

        for estudiante in self.__estudiantes:

            if estudiante.codigo == codigo_estudiante:

                self.__estudiantes.remove(estudiante)

                print("Estudiante retirado correctamente.")

                return True

        print("El estudiante no pertenece a esta clase.")

        return False

    # Muestra los datos de la clase.
    def mostrar_informacion(self):

        print("\n========== CLASE ==========")
        print("Codigo:", self.__codigo)
        print("Periodo:", self.__periodo)
        print("Curso:", self.__curso.nombre)
        print("Docente:", self.__docente.nombre_completo())
        print("Capacidad:", self.__capacidad)
        print("Vacantes:", self.vacantes_disponibles())
        print("Horario:", self.__horario)
        print("Aula:", self.__aula)
