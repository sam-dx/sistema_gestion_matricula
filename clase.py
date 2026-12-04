# ============================================================
# CLASE 5: CLASE
# Representa un grupo de un curso universitario.
# ============================================================

class Clase:

    def __init__(
        self,
        codigo,
        curso,
        docente,
        capacidad,
        horario,
        aula
    ):

        self.__codigo = codigo
        self.__curso = curso
        self.__docente = docente
        self.__capacidad = capacidad
        self.__horario = horario
        self.__aula = aula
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
    def agregar_estudiante(self, estudiante):

        if estudiante.estado != "ACTIVO":
            print("El estudiante no se encuentra activo.")
            return False

        if self.estudiante_matriculado(estudiante.codigo):
            print("El estudiante ya pertenece a esta clase.")
            return False

        if not self.tiene_vacantes():
            print("No hay vacantes en la clase", self.__codigo)
            return False

        self.__estudiantes.append(estudiante)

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
        print("Curso:", self.__curso.nombre)
        print("Docente:", self.__docente.nombre_completo())
        print("Capacidad:", self.__capacidad)
        print("Vacantes:", self.vacantes_disponibles())
        print("Horario:", self.__horario)
        print("Aula:", self.__aula)