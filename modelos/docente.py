# ============================================================
# CLASE 3: DOCENTE
# Representa a un docente universitario.
# ============================================================X
from modelos.persona import Persona, texto_obligatorio
class Docente(Persona):

    def __init__(
        self,
        dni,
        nombres,
        apellidos,
        correo,
        telefono,
        codigo_docente,
        especialidad
    ):

        # Inicializa los datos heredados.
        super().__init__(
            dni,
            nombres,
            apellidos,
            correo,
            telefono
        )

        # Atributos propios del docente.
        self.__codigo_docente = texto_obligatorio(codigo_docente, "Codigo del docente")
        self.__especialidad = texto_obligatorio(especialidad, "Especialidad")
        self.estado = "ACTIVO"

    # Devuelve el codigo del docente.
    @property
    def codigo_docente(self):
        return self.__codigo_docente

    # Devuelve la especialidad.
    @property
    def especialidad(self):
        return self.__especialidad

    # Devuelve el estado del docente.
    @property
    def estado(self):
        return self.__estado

    # Modifica el estado del docente.
    @estado.setter
    def estado(self, valor):
        if valor in ["ACTIVO", "INACTIVO"]:
            self.__estado = valor
        else:
            raise ValueError("Estado no permitido.")

    # Muestra la informacion del docente.
    def mostrar_informacion(self):

        print("\n========== DOCENTE ==========")

        super().mostrar_informacion()

        print("Codigo docente:", self.__codigo_docente)
        print("Especialidad:", self.__especialidad)
        print("Estado:", self.__estado)