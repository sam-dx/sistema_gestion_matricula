# ============================================================
# SISTEMA DE MATRICULA UNIVERSITARIA
# Escuela Profesional de Ingenieria de Sistemas
# Lenguaje: Python
# Paradigma: Programacion Orientada a Objetos
# ============================================================

from estudiante import Estudiante
from docente import Docente
from curso import Curso
from clase import Clase
from matricula import Matricula
from nota import Nota
from pago import Pago

# ============================================================
# CLASE 9: SISTEMA MATRICULA
# Administra todos los modulos del sistema.
# ============================================================

class SistemaMatricula:

    def __init__(self):

        # Diccionario de estudiantes.
        self.__estudiantes = {}

        # Diccionario de docentes.
        self.__docentes = {}

        # Diccionario de cursos.
        self.__cursos = {}

        # Diccionario de clases.
        self.__clases = {}

        # Lista de matriculas.
        self.__matriculas = []

        # Lista de notas.
        self.__notas = []

        # Lista de pagos.
        self.__pagos = []

        # Contadores para generar codigos.
        self.__contador_matriculas = 1
        self.__contador_pagos = 1

        # Periodo academico actual.
        self.__periodo = "2026-II"

    # Devuelve el periodo academico.
    @property
    def periodo(self):
        return self.__periodo

    # Modifica el periodo academico.
    def cambiar_periodo(self, nuevo_periodo):

        if not nuevo_periodo.strip():
            print("El periodo no puede estar vacio.")
            return

        self.__periodo = nuevo_periodo

        print("Periodo academico actualizado.")

# ============================================================
# METODOS DE GESTION DE ESTUDIANTES
# ============================================================

    # Registra un nuevo estudiante.
    def registrar_estudiante(self):

        print("\n===== REGISTRAR ESTUDIANTE =====")

        try:

            dni = input("DNI: ").strip()
            codigo = input("Codigo universitario: ").strip()

            if not dni.isdigit() or len(dni) != 8:
                print("El DNI debe contener 8 digitos.")
                return

            if not codigo:
                print("El codigo universitario es obligatorio.")
                return

            if codigo in self.__estudiantes:
                print("El codigo universitario ya existe.")
                return

            for estudiante in self.__estudiantes.values():

                if estudiante.dni == dni:
                    print("Ya existe un estudiante con ese DNI.")
                    return

            nombres = input("Nombres: ").strip()
            apellidos = input("Apellidos: ").strip()
            correo = input("Correo: ").strip()
            telefono = input("Telefono: ").strip()
            carrera = input("Carrera profesional: ").strip()

            try:
                ciclo = int(input("Ciclo academico: "))
            except ValueError:
                print("El ciclo debe ser un numero entero.")
                return

            if not nombres or not apellidos or not carrera:
                print("Complete los campos obligatorios.")
                return

            if ciclo < 1 or ciclo > 14:
                print("El ciclo debe estar entre 1 y 14.")
                return

            estudiante = Estudiante(
                dni,
                nombres,
                apellidos,
                correo,
                telefono,
                codigo,
                carrera,
                ciclo
            )

            self.__estudiantes[codigo] = estudiante

            print("Estudiante registrado correctamente.")

        except ValueError as error:

            print("Error:", error)

    # Busca un estudiante por su codigo.
    def buscar_estudiante(self):

        codigo = input("Ingrese el codigo universitario: ").strip()

        estudiante = self.__estudiantes.get(codigo)

        if estudiante is not None:
            estudiante.mostrar_informacion()
        else:
            print("Estudiante no encontrado.")

    # Busca un estudiante por su DNI.
    def buscar_estudiante_dni(self):

        dni = input("Ingrese el DNI: ").strip()

        for estudiante in self.__estudiantes.values():

            if estudiante.dni == dni:
                estudiante.mostrar_informacion()
                return

        print("No se encontro un estudiante con ese DNI.")

    # Muestra todos los estudiantes registrados.
    def listar_estudiantes(self):

        print("\n===== LISTA DE ESTUDIANTES =====")

        if not self.__estudiantes:
            print("No existen estudiantes registrados.")
            return

        for estudiante in self.__estudiantes.values():
            estudiante.mostrar_informacion()

    # Modifica los datos de un estudiante.
    def modificar_estudiante(self):

        codigo = input("Codigo del estudiante: ").strip()

        estudiante = self.__estudiantes.get(codigo)

        if estudiante is None:
            print("Estudiante no encontrado.")
            return

        print("Deje vacio un campo para mantener su valor actual.")

        nombres = input("Nuevos nombres: ").strip()
        apellidos = input("Nuevos apellidos: ").strip()
        correo = input("Nuevo correo: ").strip()
        telefono = input("Nuevo telefono: ").strip()

        try:

            if nombres:
                estudiante.nombres = nombres

            if apellidos:
                estudiante.apellidos = apellidos

            if correo:
                estudiante.correo = correo

            if telefono:
                estudiante.telefono = telefono

            print("Datos actualizados correctamente.")

        except ValueError as error:

            print("Error:", error)

    # Elimina un estudiante sin historial academico.
    def eliminar_estudiante(self):

        codigo = input("Codigo del estudiante: ").strip()

        estudiante = self.__estudiantes.get(codigo)

        if estudiante is None:
            print("Estudiante no encontrado.")
            return

        tiene_historial = any(
            matricula.estudiante.codigo == codigo
            for matricula in self.__matriculas
        )

        if tiene_historial:
            print(
                "No se puede eliminar: el estudiante tiene "
                "historial de matricula."
            )
            print("Se recomienda cambiar su estado a INACTIVO.")
            return

        del self.__estudiantes[codigo]

        print("Estudiante eliminado correctamente.")

    # ============================================================
    # METODOS DE GESTION DE DOCENTES
    # ============================================================

    # Registra un docente.
    def registrar_docente(self):

        print("\n===== REGISTRAR DOCENTE =====")

        dni = input("DNI: ").strip()
        codigo = input("Codigo del docente: ").strip()

        if not dni.isdigit() or len(dni) != 8:
            print("El DNI debe tener 8 digitos.")
            return

        if not codigo:
            print("El codigo del docente es obligatorio.")
            return

        if codigo in self.__docentes:
            print("El codigo del docente ya existe.")
            return

        for docente in self.__docentes.values():

            if docente.dni == dni:
                print("Ya existe un docente con ese DNI.")
                return

        nombres = input("Nombres: ").strip()
        apellidos = input("Apellidos: ").strip()
        correo = input("Correo: ").strip()
        telefono = input("Telefono: ").strip()
        especialidad = input("Especialidad: ").strip()

        if not nombres or not apellidos or not especialidad:
            print("Complete los campos obligatorios.")
            return

        try:

            docente = Docente(
                dni,
                nombres,
                apellidos,
                correo,
                telefono,
                codigo,
                especialidad
            )

            self.__docentes[codigo] = docente

            print("Docente registrado correctamente.")

        except ValueError as error:

            print("Error:", error)

        # Muestra todos los docentes.

    def listar_docentes(self):

        print("\n===== LISTA DE DOCENTES =====")

        if not self.__docentes:
            print("No hay docentes registrados.")
            return

        for docente in self.__docentes.values():
            docente.mostrar_informacion()

        # Busca un docente.

    def buscar_docente(self):

        codigo = input("Codigo del docente: ").strip()

        docente = self.__docentes.get(codigo)

        if docente is not None:
            docente.mostrar_informacion()
        else:
            print("Docente no encontrado.")

        # Cambia el estado de un docente.

    def cambiar_estado_docente(self):

        codigo = input("Codigo del docente: ").strip()

        docente = self.__docentes.get(codigo)

        if docente is None:
            print("Docente no encontrado.")
            return

        print("1. ACTIVAR")
        print("2. DESACTIVAR")

        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            docente.estado = "ACTIVO"
            print("Docente activado.")

        elif opcion == "2":

            tiene_clase = any(
                clase.docente.codigo_docente == codigo
                for clase in self.__clases.values()
            )

            if tiene_clase:
                print(
                    "No se puede desactivar al docente porque "
                    "tiene clases asignadas."
                )
                return

            docente.estado = "INACTIVO"
            print("Docente desactivado.")

        else:
            print("Opcion incorrecta.")

# ============================================================
# METODOS DE GESTION DE CURSOS
# ============================================================

    # Registra un curso.
    def registrar_curso(self):

        print("\n===== REGISTRAR CURSO =====")

        codigo = input("Codigo del curso: ").strip()

        if not codigo:
            print("El codigo es obligatorio.")
            return

        if codigo in self.__cursos:
            print("El curso ya existe.")
            return

        nombre = input("Nombre del curso: ").strip()

        try:

            creditos = float(input("Numero de creditos: "))
            ciclo = int(input("Ciclo recomendado: "))

            if creditos <= 0 or creditos > 10:
                print("Los creditos deben ser mayores que 0 y hasta 10.")
                return

            if ciclo < 1 or ciclo > 14:
                print("El ciclo debe estar entre 1 y 14.")
                return

            if not nombre:
                print("El nombre del curso es obligatorio.")
                return

            curso = Curso(
                codigo,
                nombre,
                creditos,
                ciclo
            )

            self.__cursos[codigo] = curso

            print("Curso registrado correctamente.")

        except ValueError:
            print("Ingrese valores numericos validos.")

    # Lista todos los cursos.
    def listar_cursos(self):

        print("\n===== LISTA DE CURSOS =====")

        if not self.__cursos:
            print("No hay cursos registrados.")
            return

        for curso in self.__cursos.values():
            curso.mostrar_informacion()

    # Busca un curso por su codigo.
    def buscar_curso(self):

        codigo = input("Codigo del curso: ").strip()

        curso = self.__cursos.get(codigo)

        if curso is not None:
            curso.mostrar_informacion()
        else:
            print("Curso no encontrado.")

    # Elimina un curso que no tenga clases.
    def eliminar_curso(self):

        codigo = input("Codigo del curso: ").strip()

        curso = self.__cursos.get(codigo)

        if curso is None:
            print("Curso no encontrado.")
            return

        tiene_clases = any(
            clase.curso.codigo == codigo
            for clase in self.__clases.values()
        )

        if tiene_clases:
            print(
                "No se puede eliminar el curso porque tiene "
                "clases registradas."
            )
            return

        del self.__cursos[codigo]

        print("Curso eliminado correctamente.")

# ============================================================
# METODOS DE GESTION DE CLASES
# ============================================================

    # Registra una clase.
    def registrar_clase(self):

        print("\n===== REGISTRAR CLASE =====")

        codigo = input("Codigo de la clase: ").strip()

        if not codigo:
            print("El codigo es obligatorio.")
            return

        if codigo in self.__clases:
            print("La clase ya existe.")
            return

        codigo_curso = input("Codigo del curso: ").strip()

        curso = self.__cursos.get(codigo_curso)

        if curso is None:
            print("El curso no existe.")
            return

        codigo_docente = input("Codigo del docente: ").strip()

        docente = self.__docentes.get(codigo_docente)

        if docente is None:
            print("El docente no existe.")
            return

        if docente.estado != "ACTIVO":
            print("El docente no esta activo.")
            return

        try:

            capacidad = int(input("Capacidad de estudiantes: "))

            if capacidad <= 0:
                print("La capacidad debe ser mayor que cero.")
                return

            horario = input("Horario: ").strip()
            aula = input("Aula: ").strip()

            clase = Clase(
                codigo,
                curso,
                docente,
                capacidad,
                horario,
                aula
            )

            self.__clases[codigo] = clase

            print("Clase registrada correctamente.")

        except ValueError:
            print("Ingrese una capacidad numerica valida.")

    # Lista todas las clases.
    def listar_clases(self):

        print("\n===== LISTA DE CLASES =====")

        if not self.__clases:
            print("No existen clases registradas.")
            return

        for clase in self.__clases.values():
            clase.mostrar_informacion()

    # Busca una clase.
    def buscar_clase(self):

        codigo = input("Codigo de la clase: ").strip()

        clase = self.__clases.get(codigo)

        if clase is not None:
            clase.mostrar_informacion()
        else:
            print("Clase no encontrada.")

    # Consulta las vacantes de una clase.
    def consultar_vacantes(self):

        codigo = input("Codigo de la clase: ").strip()

        clase = self.__clases.get(codigo)

        if clase is None:
            print("Clase no encontrada.")
            return

        print("Curso:", clase.curso.nombre)
        print("Capacidad:", clase.capacidad)
        print("Vacantes disponibles:", clase.vacantes_disponibles())

    # Muestra los estudiantes de una clase.
    def listar_estudiantes_clase(self):

        codigo = input("Codigo de la clase: ").strip()

        clase = self.__clases.get(codigo)

        if clase is None:
            print("Clase no encontrada.")
            return

        estudiantes = clase.estudiantes

        print("\n===== ESTUDIANTES DE LA CLASE =====")

        if not estudiantes:
            print("La clase no tiene estudiantes.")
            return

        for estudiante in estudiantes:

            print(
                estudiante.codigo,
                "-",
                estudiante.nombre_completo()
            )
# ============================================================
# METODOS DE GESTION DE MATRICULAS
# ============================================================

    # Matricula a un estudiante en una clase.
    def registrar_matricula(self):

        print("\n===== REGISTRAR MATRICULA =====")

        codigo_estudiante = input(
            "Codigo del estudiante: "
        ).strip()

        estudiante = self.__estudiantes.get(codigo_estudiante)

        if estudiante is None:
            print("El estudiante no existe.")
            return

        if estudiante.estado != "ACTIVO":
            print("El estudiante no esta activo.")
            return

        codigo_clase = input(
            "Codigo de la clase: "
        ).strip()

        clase = self.__clases.get(codigo_clase)

        if clase is None:
            print("La clase no existe.")
            return

        # Comprueba si existe una matricula activa duplicada.
        for matricula in self.__matriculas:

            if (
                matricula.estudiante.codigo == codigo_estudiante
                and matricula.clase.codigo == codigo_clase
                and matricula.periodo == self.__periodo
                and matricula.estado == "ACTIVA"
            ):

                print("El estudiante ya esta matriculado en esta clase.")
                return

        # Comprueba si existe una vacante.
        if not clase.tiene_vacantes():
            print("No hay vacantes disponibles.")
            return

        # Incorpora al estudiante a la clase.
        agregado = clase.agregar_estudiante(estudiante)

        if not agregado:
            return

        codigo_matricula = (
            "MAT-" + str(self.__contador_matriculas).zfill(5)
        )

        matricula = Matricula(
            codigo_matricula,
            estudiante,
            clase,
            self.__periodo
        )

        matricula.cambiar_estado("ACTIVA")

        self.__matriculas.append(matricula)

        self.__contador_matriculas += 1

        print("Matricula realizada correctamente.")
        print("Codigo de matricula:", codigo_matricula)

    # Lista todas las matriculas.
    def listar_matriculas(self):

        print("\n===== LISTA DE MATRICULAS =====")

        if not self.__matriculas:
            print("No existen matriculas registradas.")
            return

        for matricula in self.__matriculas:
            matricula.mostrar_informacion()

    # Busca una matricula por su codigo.
    def buscar_matricula(self):

        codigo = input("Codigo de matricula: ").strip()

        for matricula in self.__matriculas:

            if matricula.codigo == codigo:
                matricula.mostrar_informacion()
                return

        print("Matricula no encontrada.")

    # Anula una matricula.
    def anular_matricula(self):

        codigo = input("Codigo de matricula: ").strip()

        for matricula in self.__matriculas:

            if matricula.codigo == codigo:

                if matricula.estado != "ACTIVA":
                    print("La matricula no esta activa.")
                    return

                # Cambia el estado de la matricula.
                matricula.cambiar_estado("ANULADA")

                # Libera la vacante.
                matricula.clase.retirar_estudiante(
                    matricula.estudiante.codigo
                )

                print("Matricula anulada correctamente.")

                return

        print("Matricula no encontrada.")

    # Muestra las matriculas de un estudiante.
    def consultar_matriculas_estudiante(self):

        codigo = input("Codigo del estudiante: ").strip()

        estudiante = self.__estudiantes.get(codigo)

        if estudiante is None:
            print("Estudiante no encontrado.")
            return

        print("\n===== HISTORIAL DE MATRICULA =====")

        encontrado = False

        for matricula in self.__matriculas:

            if matricula.estudiante.codigo == codigo:

                matricula.mostrar_informacion()

                encontrado = True

        if not encontrado:
            print("El estudiante no tiene matriculas registradas.")

# ============================================================
# METODOS DE GESTION DE NOTAS
# ============================================================

    # Registra la nota de un estudiante.
    def registrar_nota(self):

        print("\n===== REGISTRAR NOTA =====")

        codigo_estudiante = input("Codigo del estudiante: ").strip()

        estudiante = self.__estudiantes.get(codigo_estudiante)

        if estudiante is None:
            print("Estudiante no encontrado.")
            return

        codigo_curso = input("Codigo del curso: ").strip()

        curso = self.__cursos.get(codigo_curso)

        if curso is None:
            print("Curso no encontrado.")
            return

        # Comprueba que el estudiante tenga una matricula activa.
        matriculado = any(
            matricula.estudiante.codigo == codigo_estudiante
            and matricula.clase.curso.codigo == codigo_curso
            and matricula.periodo == self.__periodo
            and matricula.estado == "ACTIVA"
            for matricula in self.__matriculas
        )

        if not matriculado:
            print(
                "El estudiante no tiene una matricula activa "
                "en este curso durante el periodo actual."
            )
            return

        # Evita registrar dos veces la nota del mismo curso.
        for nota in self.__notas:

            if (
                nota.estudiante.codigo == codigo_estudiante
                and nota.curso.codigo == codigo_curso
            ):

                print("Ya existe una nota para este estudiante y curso.")
                return

        try:

            calificacion = float(input("Calificacion de 0 a 20: "))

            nota = Nota(
                estudiante,
                curso,
                calificacion
            )

            self.__notas.append(nota)

            print("Nota registrada correctamente.")

        except ValueError as error:

            print("Error:", error)

    # Muestra todas las notas.
    def listar_notas(self):

        print("\n===== REGISTRO DE NOTAS =====")

        if not self.__notas:
            print("No existen notas registradas.")
            return

        for nota in self.__notas:
            nota.mostrar_informacion()

    # Consulta las notas de un estudiante.
    def consultar_notas_estudiante(self):

        codigo = input("Codigo del estudiante: ").strip()

        encontrado = False

        for nota in self.__notas:

            if nota.estudiante.codigo == codigo:

                nota.mostrar_informacion()

                encontrado = True

        if not encontrado:
            print("No se encontraron notas para el estudiante.")

    # Modifica una nota existente.
    def modificar_nota(self):

        codigo_estudiante = input("Codigo del estudiante: ").strip()
        codigo_curso = input("Codigo del curso: ").strip()

        for nota in self.__notas:

            if (
                nota.estudiante.codigo == codigo_estudiante
                and nota.curso.codigo == codigo_curso
            ):

                try:

                    nueva_nota = float(
                        input("Ingrese la nueva calificacion: ")
                    )

                    nota.actualizar_calificacion(nueva_nota)

                    print("Nota actualizada correctamente.")

                except ValueError as error:

                    print("Error:", error)

                return

        print("No se encontro la nota solicitada.")

    # Calcula el promedio de notas de un estudiante.
    def calcular_promedio_estudiante(self):

        codigo = input("Codigo del estudiante: ").strip()

        estudiante = self.__estudiantes.get(codigo)

        if estudiante is None:
            print("Estudiante no encontrado.")
            return

        notas_estudiante = [
            nota.calificacion
            for nota in self.__notas
            if nota.estudiante.codigo == codigo
        ]

        if not notas_estudiante:
            print("El estudiante no tiene notas registradas.")
            return

        promedio = sum(notas_estudiante) / len(notas_estudiante)

        print("Estudiante:", estudiante.nombre_completo())
        print("Cantidad de notas:", len(notas_estudiante))
        print("Promedio:", round(promedio, 2))

        if promedio >= 11:
            print("Resultado general: APROBADO")
        else:
            print("Resultado general: DESAPROBADO")

# ============================================================
# METODOS DE GESTION DE PAGOS
# ============================================================

    # Registra un pago.
    def registrar_pago(self):

        print("\n===== REGISTRAR PAGO =====")

        codigo_estudiante = input("Codigo del estudiante: ").strip()

        estudiante = self.__estudiantes.get(codigo_estudiante)

        if estudiante is None:
            print("Estudiante no encontrado.")
            return

        concepto = input("Concepto del pago: ").strip()

        if not concepto:
            print("El concepto es obligatorio.")
            return

        try:

            monto = float(input("Monto en soles: "))

            if monto <= 0:
                print("El monto debe ser mayor que cero.")
                return

            codigo_pago = "PAG-" + str(self.__contador_pagos).zfill(5)

            pago = Pago(
                codigo_pago,
                estudiante,
                concepto,
                monto
            )

            self.__pagos.append(pago)

            self.__contador_pagos += 1

            print("Pago registrado.")
            print("Codigo de pago:", codigo_pago)

        except ValueError as error:

            print("Error:", error)

    # Confirma un pago registrado.
    def confirmar_pago(self):

        codigo = input("Codigo de pago: ").strip()

        for pago in self.__pagos:

            if pago.codigo == codigo:

                if pago.estado == "PAGADO":
                    print("El pago ya fue confirmado.")
                    return

                pago.confirmar_pago()

                return

        print("Pago no encontrado.")

    # Lista todos los pagos.
    def listar_pagos(self):

        print("\n===== LISTA DE PAGOS =====")

        if not self.__pagos:
            print("No hay pagos registrados.")
            return

        for pago in self.__pagos:
            pago.mostrar_informacion()

    # Calcula los pagos pendientes de un estudiante.
    def consultar_deuda(self):

        codigo = input("Codigo del estudiante: ").strip()

        estudiante = self.__estudiantes.get(codigo)

        if estudiante is None:
            print("Estudiante no encontrado.")
            return

        deuda = 0

        for pago in self.__pagos:

            if (
                pago.estudiante.codigo == codigo
                and pago.estado == "PENDIENTE"
            ):

                deuda += pago.monto

        print("Estudiante:", estudiante.nombre_completo())
        print("Deuda pendiente: S/.", format(deuda, ".2f"))

# ============================================================
# METODOS DE REPORTES
# ============================================================

    # Muestra un resumen general del sistema.
    def reporte_general(self):

        print("\n========== REPORTE GENERAL ==========")

        print("Periodo academico:", self.__periodo)

        print("Total de estudiantes:", len(self.__estudiantes))
        print("Total de docentes:", len(self.__docentes))
        print("Total de cursos:", len(self.__cursos))
        print("Total de clases:", len(self.__clases))

        matriculas_activas = sum(
            1
            for matricula in self.__matriculas
            if matricula.estado == "ACTIVA"
        )

        matriculas_anuladas = sum(
            1
            for matricula in self.__matriculas
            if matricula.estado == "ANULADA"
        )

        print("Matriculas activas:", matriculas_activas)
        print("Matriculas anuladas:", matriculas_anuladas)

        print("Total de notas:", len(self.__notas))
        print("Total de pagos:", len(self.__pagos))

    # Reporte de vacantes por clase.
    def reporte_vacantes(self):

        print("\n========== REPORTE DE VACANTES ==========")

        if not self.__clases:
            print("No hay clases registradas.")
            return

        for clase in self.__clases.values():

            print("\nClase:", clase.codigo)
            print("Curso:", clase.curso.nombre)
            print("Capacidad:", clase.capacidad)
            print("Ocupadas:", len(clase.estudiantes))
            print("Disponibles:", clase.vacantes_disponibles())

    # Reporte de estudiantes aprobados.
    def reporte_aprobados(self):

        print("\n========== ESTUDIANTES APROBADOS ==========")

        if not self.__notas:
            print("No existen notas registradas.")
            return

        for nota in self.__notas:

            if nota.esta_aprobado():

                print(
                    nota.estudiante.codigo,
                    "-",
                    nota.estudiante.nombre_completo(),
                    "-",
                    nota.curso.nombre,
                    "-",
                    nota.calificacion
                )

    # Reporte de estudiantes desaprobados.
    def reporte_desaprobados(self):

        print("\n========== ESTUDIANTES DESAPROBADOS ==========")

        if not self.__notas:
            print("No existen notas registradas.")
            return

        for nota in self.__notas:

            if not nota.esta_aprobado():

                print(
                    nota.estudiante.codigo,
                    "-",
                    nota.estudiante.nombre_completo(),
                    "-",
                    nota.curso.nombre,
                    "-",
                    nota.calificacion
                )

    # Calcula los ingresos de los pagos confirmados.
    def reporte_ingresos(self):

        print("\n========== REPORTE DE INGRESOS ==========")

        total = sum(
            pago.monto
            for pago in self.__pagos
            if pago.estado == "PAGADO"
        )

        pendientes = sum(
            pago.monto
            for pago in self.__pagos
            if pago.estado == "PENDIENTE"
        )

        print("Ingresos registrados: S/.", format(total, ".2f"))

        print(
            "Pagos pendientes: S/.",
            format(pendientes, ".2f")
        )

# ============================================================
# SUBMENU DE ESTUDIANTES
# ============================================================

    # Presenta las operaciones de estudiantes.
    def menu_estudiantes(self):

        while True:

            print("\n========== MENU ESTUDIANTES ==========")
            print("1. Registrar estudiante")
            print("2. Buscar por codigo")
            print("3. Buscar por DNI")
            print("4. Listar estudiantes")
            print("5. Modificar estudiante")
            print("6. Eliminar estudiante")
            print("0. Regresar")

            opcion = input("Seleccione una opcion: ").strip()

            if opcion == "1":
                self.registrar_estudiante()

            elif opcion == "2":
                self.buscar_estudiante()

            elif opcion == "3":
                self.buscar_estudiante_dni()

            elif opcion == "4":
                self.listar_estudiantes()

            elif opcion == "5":
                self.modificar_estudiante()

            elif opcion == "6":
                self.eliminar_estudiante()

            elif opcion == "0":
                break

            else:
                print("Opcion incorrecta.")

# ============================================================
# SUBMENU DE DOCENTES
# ============================================================

    # Presenta las operaciones de docentes.
    def menu_docentes(self):

        while True:

            print("\n========== MENU DOCENTES ==========")
            print("1. Registrar docente")
            print("2. Buscar docente")
            print("3. Listar docentes")
            print("4. Cambiar estado del docente")
            print("0. Regresar")

            opcion = input("Seleccione una opcion: ").strip()

            if opcion == "1":
                self.registrar_docente()

            elif opcion == "2":
                self.buscar_docente()

            elif opcion == "3":
                self.listar_docentes()

            elif opcion == "4":
                self.cambiar_estado_docente()

            elif opcion == "0":
                break

            else:
                print("Opcion incorrecta.")

# ============================================================
# SUBMENU DE CURSOS
# ============================================================

    # Presenta las operaciones de cursos.
    def menu_cursos(self):

        while True:

            print("\n========== MENU CURSOS ==========")
            print("1. Registrar curso")
            print("2. Buscar curso")
            print("3. Listar cursos")
            print("4. Eliminar curso")
            print("0. Regresar")

            opcion = input("Seleccione una opcion: ").strip()

            if opcion == "1":
                self.registrar_curso()

            elif opcion == "2":
                self.buscar_curso()

            elif opcion == "3":
                self.listar_cursos()

            elif opcion == "4":
                self.eliminar_curso()

            elif opcion == "0":
                break

            else:
                print("Opcion incorrecta.")

# ============================================================
# SUBMENU DE CLASES
# ============================================================

    # Presenta las operaciones de clases.
    def menu_clases(self):

        while True:

            print("\n========== MENU CLASES ==========")
            print("1. Registrar clase")
            print("2. Buscar clase")
            print("3. Listar clases")
            print("4. Consultar vacantes")
            print("5. Listar estudiantes de una clase")
            print("0. Regresar")

            opcion = input("Seleccione una opcion: ").strip()

            if opcion == "1":
                self.registrar_clase()

            elif opcion == "2":
                self.buscar_clase()

            elif opcion == "3":
                self.listar_clases()

            elif opcion == "4":
                self.consultar_vacantes()

            elif opcion == "5":
                self.listar_estudiantes_clase()

            elif opcion == "0":
                break

            else:
                print("Opcion incorrecta.")

# ============================================================
# SUBMENU DE MATRICULAS
# ============================================================

    # Presenta las operaciones de matricula.
    def menu_matriculas(self):

        while True:

            print("\n========== MENU MATRICULAS ==========")
            print("1. Registrar matricula")
            print("2. Buscar matricula")
            print("3. Listar matriculas")
            print("4. Anular matricula")
            print("5. Consultar historial del estudiante")
            print("0. Regresar")

            opcion = input("Seleccione una opcion: ").strip()

            if opcion == "1":
                self.registrar_matricula()

            elif opcion == "2":
                self.buscar_matricula()

            elif opcion == "3":
                self.listar_matriculas()

            elif opcion == "4":
                self.anular_matricula()

            elif opcion == "5":
                self.consultar_matriculas_estudiante()

            elif opcion == "0":
                break

            else:
                print("Opcion incorrecta.")

# ============================================================
# SUBMENU DE NOTAS
# ============================================================

    # Presenta las operaciones de notas.
    def menu_notas(self):

        while True:

            print("\n========== MENU NOTAS ==========")
            print("1. Registrar nota")
            print("2. Listar notas")
            print("3. Consultar notas de estudiante")
            print("4. Modificar nota")
            print("5. Calcular promedio")
            print("6. Reporte de aprobados")
            print("7. Reporte de desaprobados")
            print("0. Regresar")

            opcion = input("Seleccione una opcion: ").strip()

            if opcion == "1":
                self.registrar_nota()

            elif opcion == "2":
                self.listar_notas()

            elif opcion == "3":
                self.consultar_notas_estudiante()

            elif opcion == "4":
                self.modificar_nota()

            elif opcion == "5":
                self.calcular_promedio_estudiante()

            elif opcion == "6":
                self.reporte_aprobados()

            elif opcion == "7":
                self.reporte_desaprobados()

            elif opcion == "0":
                break

            else:
                print("Opcion incorrecta.")
# ============================================================
# SUBMENU DE PAGOS
# ============================================================

    # Presenta las operaciones de pagos.
    def menu_pagos(self):

        while True:

            print("\n========== MENU PAGOS ==========")
            print("1. Registrar pago")
            print("2. Confirmar pago")
            print("3. Listar pagos")
            print("4. Consultar deuda")
            print("5. Reporte de ingresos")
            print("0. Regresar")

            opcion = input("Seleccione una opcion: ").strip()

            if opcion == "1":
                self.registrar_pago()

            elif opcion == "2":
                self.confirmar_pago()

            elif opcion == "3":
                self.listar_pagos()

            elif opcion == "4":
                self.consultar_deuda()

            elif opcion == "5":
                self.reporte_ingresos()

            elif opcion == "0":
                break

            else:
                print("Opcion incorrecta.")

# ============================================================
# SUBMENU DE REPORTES
# ============================================================

    # Presenta los reportes del sistema.
    def menu_reportes(self):

        while True:

            print("\n========== MENU REPORTES ==========")
            print("1. Reporte general")
            print("2. Reporte de vacantes")
            print("3. Reporte de aprobados")
            print("4. Reporte de desaprobados")
            print("5. Reporte de ingresos")
            print("0. Regresar")

            opcion = input("Seleccione una opcion: ").strip()

            if opcion == "1":
                self.reporte_general()

            elif opcion == "2":
                self.reporte_vacantes()

            elif opcion == "3":
                self.reporte_aprobados()

            elif opcion == "4":
                self.reporte_desaprobados()

            elif opcion == "5":
                self.reporte_ingresos()

            elif opcion == "0":
                break

            else:
                print("Opcion incorrecta.")

# ============================================================
# MENU PRINCIPAL
# ============================================================

    # Ejecuta el sistema de matricula.
    def ejecutar(self):

        while True:

            print("\n")
            print("==============================================")
            print("     SISTEMA DE MATRICULA UNIVERSITARIA")
            print("     ESCUELA PROFESIONAL DE INGENIERIA")
            print("==============================================")

            print("Periodo academico:", self.__periodo)

            print("\n1. Gestion de estudiantes")
            print("2. Gestion de docentes")
            print("3. Gestion de cursos")
            print("4. Gestion de clases")
            print("5. Gestion de matriculas")
            print("6. Gestion de notas")
            print("7. Gestion de pagos")
            print("8. Reportes")
            print("9. Cambiar periodo academico")
            print("0. Salir")

            opcion = input("\nSeleccione una opcion: ").strip()

            if opcion == "1":
                self.menu_estudiantes()

            elif opcion == "2":
                self.menu_docentes()

            elif opcion == "3":
                self.menu_cursos()

            elif opcion == "4":
                self.menu_clases()

            elif opcion == "5":
                self.menu_matriculas()

            elif opcion == "6":
                self.menu_notas()

            elif opcion == "7":
                self.menu_pagos()

            elif opcion == "8":
                self.menu_reportes()

            elif opcion == "9":

                nuevo_periodo = input(
                    "Ingrese el nuevo periodo academico: "
                )

                self.cambiar_periodo(nuevo_periodo)

            elif opcion == "0":

                print("\nCerrando el sistema de matricula...")
                print("Gracias por utilizar el programa.")

                break

            else:

                print("Opcion incorrecta. Intente nuevamente.")

# ============================================================
# PROGRAMA PRINCIPAL
# Punto de entrada de la aplicacion.
# ============================================================

if __name__ == "__main__":

    sistema = SistemaMatricula()

    sistema.ejecutar()



