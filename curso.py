# ============================================================
# CLASE 4: CURSO
# Representa una asignatura del plan de estudios.
# ============================================================

class Curso:

    def __init__(self, codigo, nombre, creditos, ciclo):
        self.__codigo = codigo
        self.__nombre = nombre
        self.__creditos = creditos
        self.__ciclo = ciclo

    # Devuelve el codigo del curso.
    @property
    def codigo(self):
        return self.__codigo

    # Devuelve el nombre del curso.
    @property
    def nombre(self):
        return self.__nombre

    # Devuelve los creditos.
    @property
    def creditos(self):
        return self.__creditos

    # Devuelve el ciclo recomendado.
    @property
    def ciclo(self):
        return self.__ciclo

    # Muestra los datos del curso.
    def mostrar_informacion(self):

        print("\nCodigo:", self.__codigo)
        print("Curso:", self.__nombre)
        print("Creditos:", self.__creditos)
        print("Ciclo recomendado:", self.__ciclo)
