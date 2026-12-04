"""Coordina los registros y las reglas de matricula universitaria."""

from modelos.clase import Clase
from modelos.curso import Curso
from modelos.docente import Docente
from modelos.estudiante import Estudiante
from modelos.matricula import Matricula
from modelos.nota import Nota
from modelos.pago import Pago
from modelos.periodo import PERIODO_INICIAL, validar_periodo
from modelos.persona import Persona
from persistencia import cargar_datos, guardar_datos


class SistemaMatricula:

    def __init__(self, archivo_datos=None):
        self.__archivo_datos = archivo_datos
        datos = cargar_datos(archivo_datos) if archivo_datos is not None else None
        datos = datos or {}
        self.__estudiantes = datos.get("estudiantes", {})
        self.__docentes = datos.get("docentes", {})
        self.__cursos = datos.get("cursos", {})
        self.__clases = datos.get("clases", {})
        self.__matriculas = datos.get("matriculas", [])
        self.__notas = datos.get("notas", [])
        self.__pagos = datos.get("pagos", [])
        self.__contador_matriculas = datos.get("contador_matriculas", 1)
        self.__contador_pagos = datos.get("contador_pagos", 1)
        self.__periodo = datos.get("periodo", PERIODO_INICIAL)

    def __guardar(self):
        if self.__archivo_datos is not None:
            guardar_datos(self.__archivo_datos, {
                "estudiantes": self.__estudiantes,
                "docentes": self.__docentes,
                "cursos": self.__cursos,
                "clases": self.__clases,
                "matriculas": self.__matriculas,
                "notas": self.__notas,
                "pagos": self.__pagos,
                "contador_matriculas": self.__contador_matriculas,
                "contador_pagos": self.__contador_pagos,
                "periodo": self.__periodo,
            })

    @property
    def periodo(self):
        return self.__periodo

    def cambiar_periodo(self, nuevo_periodo):
        self.__periodo = validar_periodo(nuevo_periodo)
        self.__guardar()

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
        self.__guardar()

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
        self.__guardar()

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
        self.__guardar()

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
        self.__guardar()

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
        self.__guardar()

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
        self.__guardar()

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
        self.__guardar()

    def validar_codigo_clase(self, codigo):
        if not codigo:
            raise ValueError("El codigo es obligatorio.")
        if self.buscar_clase(codigo) is not None:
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
        clase = Clase(codigo, curso, docente, capacidad, horario, aula, self.__periodo)
        self.validar_codigo_clase(clase.codigo)
        self.__clases[clase.periodo, clase.codigo] = clase
        self.__guardar()

    def buscar_clase(self, codigo):
        return self.__clases.get((self.__periodo, codigo))

    def listar_clases(self):
        return [clase for clase in self.__clases.values() if clase.periodo == self.__periodo]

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
        self.__guardar()
        return matricula

    def listar_matriculas(self):
        return [matricula for matricula in self.__matriculas if matricula.periodo == self.__periodo]

    def buscar_matricula(self, codigo):
        for matricula in self.listar_matriculas():
            if matricula.codigo == codigo:
                return matricula
        return None

    def anular_matricula(self, codigo):
        matricula = self.buscar_matricula(codigo)
        if matricula is None:
            raise ValueError("Matricula no encontrada.")
        if matricula.estado != "ACTIVA":
            raise ValueError("La matricula no esta activa.")
        if matricula.cambiar_estado("ANULADA"):
            self.__guardar()
            return True
        return False

    def consultar_matriculas_estudiante(self, codigo):
        return [
            matricula for matricula in self.listar_matriculas()
            if matricula.estudiante.codigo == codigo
        ]

    # Notas

    def buscar_nota(self, codigo_estudiante, codigo_curso):
        for nota in self.listar_notas():
            if nota.estudiante.codigo == codigo_estudiante and nota.curso.codigo == codigo_curso:
                return nota
        return None

    def validar_alta_nota(self, codigo_estudiante, codigo_curso):
        if self.buscar_estudiante(codigo_estudiante) is None:
            raise ValueError("Estudiante no encontrado.")
        if self.buscar_curso(codigo_curso) is None:
            raise ValueError("Curso no encontrado.")
        self.__validar_matricula_para_nota(codigo_estudiante, codigo_curso)
        if self.buscar_nota(codigo_estudiante, codigo_curso) is not None:
            raise ValueError("Ya existe una nota para este estudiante y curso.")

    def __validar_matricula_para_nota(self, codigo_estudiante, codigo_curso):
        if not any(
            matricula.estudiante.codigo == codigo_estudiante
            and matricula.clase.curso.codigo == codigo_curso
            and matricula.estado == "ACTIVA"
            for matricula in self.listar_matriculas()
        ):
            raise ValueError("El estudiante no tiene una matricula activa en este curso durante el periodo actual.")

    def registrar_nota(self, codigo_estudiante, codigo_curso, calificacion):
        self.validar_alta_nota(codigo_estudiante, codigo_curso)
        nota = Nota(self.buscar_estudiante(codigo_estudiante), self.buscar_curso(codigo_curso),
                    calificacion, self.__periodo)
        self.__notas.append(nota)
        self.__guardar()

    def listar_notas(self):
        return [nota for nota in self.__notas if nota.periodo == self.__periodo]

    def consultar_notas_estudiante(self, codigo):
        return [nota for nota in self.listar_notas() if nota.estudiante.codigo == codigo]

    def modificar_nota(self, codigo_estudiante, codigo_curso, calificacion):
        nota = self.buscar_nota(codigo_estudiante, codigo_curso)
        if nota is None:
            raise ValueError("No se encontro la nota solicitada.")
        self.__validar_matricula_para_nota(codigo_estudiante, codigo_curso)
        nota.actualizar_calificacion(calificacion)
        self.__guardar()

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
        pago = Pago(codigo, estudiante, concepto, monto, self.__periodo)
        self.__pagos.append(pago)
        self.__contador_pagos += 1
        self.__guardar()
        return pago

    def confirmar_pago(self, codigo):
        for pago in self.listar_pagos():
            if pago.codigo == codigo:
                pendiente = pago.estado == "PENDIENTE"
                pago.confirmar_pago()
                if pendiente:
                    self.__guardar()
                return
        raise ValueError("Pago no encontrado.")

    def listar_pagos(self):
        return [pago for pago in self.__pagos if pago.periodo == self.__periodo]

    def consultar_deuda(self, codigo):
        return sum(
            pago.monto for pago in self.listar_pagos()
            if pago.estudiante.codigo == codigo and pago.estado == "PENDIENTE"
        )

    # Datos para reportes

    def resumen_general(self):
        matriculas = self.listar_matriculas()
        return {
            "Periodo academico": self.__periodo,
            "Total de estudiantes": len(self.__estudiantes),
            "Total de docentes": len(self.__docentes),
            "Total de cursos": len(self.__cursos),
            "Total de clases": len(self.listar_clases()),
            "Matriculas activas": sum(m.estado == "ACTIVA" for m in matriculas),
            "Matriculas anuladas": sum(m.estado == "ANULADA" for m in matriculas),
            "Total de notas": len(self.listar_notas()),
            "Total de pagos": len(self.listar_pagos()),
        }

    def calcular_ingresos(self):
        pagos = self.listar_pagos()
        ingresos = sum(pago.monto for pago in pagos if pago.estado == "PAGADO")
        pendientes = sum(pago.monto for pago in pagos if pago.estado == "PENDIENTE")
        return ingresos, pendientes
