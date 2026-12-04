# ============================================================
# CLASE 2: ESTUDIANTE
# Representa a un estudiante universitario.
# ============================================================
from modelos.persona import Persona, texto_obligatorio, validar_ciclo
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
        self.__codigo = texto_obligatorio(codigo, "Codigo universitario")
        self.__carrera = texto_obligatorio(carrera, "Carrera")
        self.actualizar_ciclo(ciclo)
        self.estado = "ACTIVO"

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

        validar_ciclo(nuevo_ciclo)

        self.__ciclo = nuevo_ciclo

    # Muestra los datos del estudiante.
    def mostrar_informacion(self):

        print("\n========== ESTUDIANTE ==========")

        super().mostrar_informacion()

        print("Codigo:", self.__codigo)
        print("Carrera:", self.__carrera)
        print("Ciclo:", self.__ciclo)
        print("Estado:", self.__estado)