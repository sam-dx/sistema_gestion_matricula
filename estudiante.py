# ============================================================
# CLASE 2: ESTUDIANTE
# Representa a un estudiante universitario.
# ============================================================
from persona import Persona
class Estudiante(Persona):

    def __init__(
        self,
        dni,
        nombres,
        apellidos,
        correo,
        telefono,
        codigo,
        carrera,
        ciclo
    ):

        # Inicializa los atributos heredados de Persona.
        super().__init__(
            dni,
            nombres,
            apellidos,
            correo,
            telefono
        )

        # Atributos propios del estudiante.
        self.__codigo = codigo
        self.__carrera = carrera
        self.__ciclo = ciclo
        self.__estado = "ACTIVO"

    # Devuelve el codigo universitario.
    @property
    def codigo(self):
        return self.__codigo

    # Devuelve la carrera profesional.
    @property
    def carrera(self):
        return self.__carrera

    # Devuelve el ciclo academico.
    @property
    def ciclo(self):
        return self.__ciclo

    # Devuelve el estado del estudiante.
    @property
    def estado(self):
        return self.__estado

    # Modifica el estado del estudiante.
    @estado.setter
    def estado(self, valor):
        if valor in ["ACTIVO", "INACTIVO"]:
            self.__estado = valor
        else:
            raise ValueError("Estado no permitido.")

    # Modifica el ciclo academico.
    def actualizar_ciclo(self, nuevo_ciclo):

        if nuevo_ciclo < 1 or nuevo_ciclo > 14:
            raise ValueError("El ciclo debe estar entre 1 y 14.")

        self.__ciclo = nuevo_ciclo

    # Muestra los datos del estudiante.
    def mostrar_informacion(self):

        print("\n========== ESTUDIANTE ==========")

        super().mostrar_informacion()

        print("Codigo:", self.__codigo)
        print("Carrera:", self.__carrera)
        print("Ciclo:", self.__ciclo)
        print("Estado:", self.__estado)