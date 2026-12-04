"""Coordina los registros y las reglas de matricula universitaria."""

from modelos.clase import Clase
from modelos.curso import Curso
from modelos.docente import Docente
from modelos.estudiante import Estudiante
from modelos.matricula import Matricula
from modelos.nota import Nota
from modelos.pago import Pago
from modelos.persona import Persona


class SistemaMatricula:

    def __init__(self):
        self.__estudiantes = {}
        self.__docentes = {}
        self.__cursos = {}
        self.__clases = {}
        self.__matriculas = []
        self.__notas = []
        self.__pagos = []
        self.__contador_matriculas = 1
        self.__contador_pagos = 1
        self.__periodo = "2026-II"

    @property
    def periodo(self):
        return self.__periodo

    def cambiar_periodo(self, nuevo_periodo):
        if not isinstance(nuevo_periodo, str) or not nuevo_periodo.strip():
            raise ValueError("El periodo no puede estar vacio.")
        self.__periodo = nuevo_periodo.strip()

    # Estudiantes

    def validar_alta_estudiante(self, dni, codigo):
        if not isinstance(dni, str) or len(dni) != 8 or not dni.isascii() or not dni.isdigit():
            raise ValueError("El DNI debe contener 8 digitos.")
        if not codigo:
            raise ValueError("El codigo universitario es obligatorio.")
        if codigo in self.__estudiantes:
            raise ValueError("El codigo universitario ya existe.")
        if self.buscar_estudiante_dni(dni) is not None:
            raise ValueError("Ya existe un estudiante con ese DNI.")

    def registrar_estudiante(self, dni, codigo, nombres, apellidos, correo, telefono, carrera, ciclo):
        estudiante = Estudiante(dni, nombres, apellidos, correo, telefono, codigo, carrera, ciclo)
        self.validar_alta_estudiante(estudiante.dni, estudiante.codigo)
        self.__estudiantes[estudiante.codigo] = estudiante

    def buscar_estudiante(self, codigo):
        return self.__estudiantes.get(codigo)

    def buscar_estudiante_dni(self, dni):
        for estudiante in self.__estudiantes.values():
            if estudiante.dni == dni:
                return estudiante
        return None

    def listar_estudiantes(self):
        return list(self.__estudiantes.values())

    def modificar_estudiante(self, codigo, nombres, apellidos, correo, telefono):
        estudiante = self.buscar_estudiante(codigo)
        if estudiante is None:
            raise ValueError("Estudiante no encontrado.")

        # Valida todos los cambios antes de modificar el registro.
        datos = Persona(
            estudiante.dni,
            estudiante.nombres if nombres == "" else nombres,
            estudiante.apellidos if apellidos == "" else apellidos,
            estudiante.correo if correo == "" else correo,
            estudiante.telefono if telefono == "" else telefono,
        )
        estudiante.nombres = datos.nombres
        estudiante.apellidos = datos.apellidos
        estudiante.correo = datos.correo
        estudiante.telefono = datos.telefono

    def eliminar_estudiante(self, codigo):
        if self.buscar_estudiante(codigo) is None:
            raise ValueError("Estudiante no encontrado.")

        tiene_historial = any(
            registro.estudiante.codigo == codigo
            for registros in (self.__matriculas, self.__notas, self.__pagos)
            for registro in registros
        )
        if tiene_historial:
            raise ValueError("No se puede eliminar: el estudiante tiene matriculas, notas o pagos asociados.")
        del self.__estudiantes[codigo]

    # Docentes

    def validar_alta_docente(self, dni, codigo):
        if not isinstance(dni, str) or len(dni) != 8 or not dni.isascii() or not dni.isdigit():
            raise ValueError("El DNI debe tener 8 digitos.")
        if not codigo:
            raise ValueError("El codigo del docente es obligatorio.")
        if codigo in self.__docentes:
            raise ValueError("El codigo del docente ya existe.")
        if any(docente.dni == dni for docente in self.__docentes.values()):
            raise ValueError("Ya existe un docente con ese DNI.")

    def registrar_docente(self, dni, codigo, nombres, apellidos, correo, telefono, especialidad):
        docente = Docente(dni, nombres, apellidos, correo, telefono, codigo, especialidad)
        self.validar_alta_docente(docente.dni, docente.codigo_docente)
        self.__docentes[docente.codigo_docente] = docente

    def buscar_docente(self, codigo):
        return self.__docentes.get(codigo)

    def listar_docentes(self):
        return list(self.__docentes.values())

    def cambiar_estado_docente(self, codigo, estado):
        docente = self.buscar_docente(codigo)
        if docente is None:
            raise ValueError("Docente no encontrado.")
        if estado == "INACTIVO" and any(
            clase.docente.codigo_docente == codigo for clase in self.__clases.values()
        ):
            raise ValueError("No se puede desactivar al docente porque tiene clases asignadas.")
        docente.estado = estado

    # Cursos y clases

    def validar_codigo_curso(self, codigo):
        if not codigo:
            raise ValueError("El codigo es obligatorio.")
        if codigo in self.__cursos:
            raise ValueError("El curso ya existe.")

    def registrar_curso(self, codigo, nombre, creditos, ciclo):
        curso = Curso(codigo, nombre, creditos, ciclo)
        self.validar_codigo_curso(curso.codigo)
        self.__cursos[curso.codigo] = curso

    def buscar_curso(self, codigo):
        return self.__cursos.get(codigo)

    def listar_cursos(self):
        return list(self.__cursos.values())

    def eliminar_curso(self, codigo):
        if self.buscar_curso(codigo) is None:
            raise ValueError("Curso no encontrado.")
        if any(clase.curso.codigo == codigo for clase in self.__clases.values()):
            raise ValueError("No se puede eliminar el curso porque tiene clases registradas.")
        if any(nota.curso.codigo == codigo for nota in self.__notas):
            raise ValueError("No se puede eliminar el curso porque tiene notas registradas.")
        del self.__cursos[codigo]

    def validar_codigo_clase(self, codigo):
        if not codigo:
            raise ValueError("El codigo es obligatorio.")
        if codigo in self.__clases:
            raise ValueError("La clase ya existe.")

    def obtener_docente_activo(self, codigo):
        docente = self.buscar_docente(codigo)
        if docente is None:
            raise ValueError("El docente no existe.")
        if docente.estado != "ACTIVO":
            raise ValueError("El docente no esta activo.")
        return docente

    def registrar_clase(self, codigo, codigo_curso, codigo_docente, capacidad, horario, aula):
        curso = self.buscar_curso(codigo_curso)
        if curso is None:
            raise ValueError("El curso no existe.")
        docente = self.obtener_docente_activo(codigo_docente)
        clase = Clase(codigo, curso, docente, capacidad, horario, aula)
        self.validar_codigo_clase(clase.codigo)
        self.__clases[clase.codigo] = clase

    def buscar_clase(self, codigo):
        return self.__clases.get(codigo)

    def listar_clases(self):
        return list(self.__clases.values())

    # Matriculas

    def obtener_estudiante_activo(self, codigo):
        estudiante = self.buscar_estudiante(codigo)
        if estudiante is None:
            raise ValueError("El estudiante no existe.")
        if estudiante.estado != "ACTIVO":
            raise ValueError("El estudiante no esta activo.")
        return estudiante

    def registrar_matricula(self, codigo_estudiante, codigo_clase):
        estudiante = self.obtener_estudiante_activo(codigo_estudiante)
        clase = self.buscar_clase(codigo_clase)
        if clase is None:
            raise ValueError("La clase no existe.")

        if any(
            matricula.estudiante.codigo == codigo_estudiante
            and matricula.clase.codigo == codigo_clase
            and matricula.periodo == self.__periodo
            and matricula.estado == "ACTIVA"
            for matricula in self.__matriculas
        ):
            raise ValueError("El estudiante ya esta matriculado en esta clase.")
        if not clase.tiene_vacantes():
            raise ValueError("No hay vacantes disponibles.")

        codigo = f"MAT-{self.__contador_matriculas:05d}"
        matricula = Matricula(codigo, estudiante, clase, self.__periodo)
        if not matricula.cambiar_estado("ACTIVA"):
            return None
        self.__matriculas.append(matricula)
        self.__contador_matriculas += 1
        return matricula

    def listar_matriculas(self):
        return self.__matriculas.copy()

    def buscar_matricula(self, codigo):
        for matricula in self.__matriculas:
            if matricula.codigo == codigo:
                return matricula
        return None

    def anular_matricula(self, codigo):
        matricula = self.buscar_matricula(codigo)
        if matricula is None:
            raise ValueError("Matricula no encontrada.")
        if matricula.estado != "ACTIVA":
            raise ValueError("La matricula no esta activa.")
        return matricula.cambiar_estado("ANULADA")

    def consultar_matriculas_estudiante(self, codigo):
        return [
            matricula for matricula in self.__matriculas
            if matricula.estudiante.codigo == codigo
        ]

    # Notas

    def buscar_nota(self, codigo_estudiante, codigo_curso):
        for nota in self.__notas:
            if nota.estudiante.codigo == codigo_estudiante and nota.curso.codigo == codigo_curso:
                return nota
        return None

    def validar_alta_nota(self, codigo_estudiante, codigo_curso):
        if self.buscar_estudiante(codigo_estudiante) is None:
            raise ValueError("Estudiante no encontrado.")
        if self.buscar_curso(codigo_curso) is None:
            raise ValueError("Curso no encontrado.")
        if not any(
            matricula.estudiante.codigo == codigo_estudiante
            and matricula.clase.curso.codigo == codigo_curso
            and matricula.periodo == self.__periodo
            and matricula.estado == "ACTIVA"
            for matricula in self.__matriculas
        ):
            raise ValueError("El estudiante no tiene una matricula activa en este curso durante el periodo actual.")
        if self.buscar_nota(codigo_estudiante, codigo_curso) is not None:
            raise ValueError("Ya existe una nota para este estudiante y curso.")

    def registrar_nota(self, codigo_estudiante, codigo_curso, calificacion):
        self.validar_alta_nota(codigo_estudiante, codigo_curso)
        nota = Nota(self.buscar_estudiante(codigo_estudiante), self.buscar_curso(codigo_curso), calificacion)
        self.__notas.append(nota)

    def listar_notas(self):
        return self.__notas.copy()

    def consultar_notas_estudiante(self, codigo):
        return [nota for nota in self.__notas if nota.estudiante.codigo == codigo]

    def modificar_nota(self, codigo_estudiante, codigo_curso, calificacion):
        nota = self.buscar_nota(codigo_estudiante, codigo_curso)
        if nota is None:
            raise ValueError("No se encontro la nota solicitada.")
        nota.actualizar_calificacion(calificacion)

    def calcular_promedio_estudiante(self, codigo):
        notas = self.consultar_notas_estudiante(codigo)
        if not notas:
            return None, 0
        return sum(nota.calificacion for nota in notas) / len(notas), len(notas)

    # Pagos

    def registrar_pago(self, codigo_estudiante, concepto, monto):
        estudiante = self.buscar_estudiante(codigo_estudiante)
        if estudiante is None:
            raise ValueError("Estudiante no encontrado.")
        codigo = f"PAG-{self.__contador_pagos:05d}"
        pago = Pago(codigo, estudiante, concepto, monto)
        self.__pagos.append(pago)
        self.__contador_pagos += 1
        return pago

    def confirmar_pago(self, codigo):
        for pago in self.__pagos:
            if pago.codigo == codigo:
                pago.confirmar_pago()
                return
        raise ValueError("Pago no encontrado.")

    def listar_pagos(self):
        return self.__pagos.copy()

    def consultar_deuda(self, codigo):
        return sum(
            pago.monto for pago in self.__pagos
            if pago.estudiante.codigo == codigo and pago.estado == "PENDIENTE"
        )

    # Datos para reportes

    def resumen_general(self):
        return {
            "Periodo academico": self.__periodo,
            "Total de estudiantes": len(self.__estudiantes),
            "Total de docentes": len(self.__docentes),
            "Total de cursos": len(self.__cursos),
            "Total de clases": len(self.__clases),
            "Matriculas activas": sum(m.estado == "ACTIVA" for m in self.__matriculas),
            "Matriculas anuladas": sum(m.estado == "ANULADA" for m in self.__matriculas),
            "Total de notas": len(self.__notas),
            "Total de pagos": len(self.__pagos),
        }

    def calcular_ingresos(self):
        ingresos = sum(pago.monto for pago in self.__pagos if pago.estado == "PAGADO")
        pendientes = sum(pago.monto for pago in self.__pagos if pago.estado == "PENDIENTE")
        return ingresos, pendientes
