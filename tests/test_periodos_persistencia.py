import json
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from sistema_matricula import SistemaMatricula


def crear_catalogos(sistema):
    sistema.registrar_estudiante(
        "01234567", "E1", "Ana", "Perez", "ana@example.com", "987654321", "Sistemas", 1
    )
    sistema.registrar_docente(
        "12345678", "D1", "Luis", "Diaz", "luis@example.com", "987654322", "POO"
    )
    sistema.registrar_curso("C1", "POO", 4, 1)


def crear_clase(sistema, capacidad=1):
    sistema.registrar_clase("G1", "C1", "D1", capacidad, "Lunes", "A1")


class PruebasPeriodos(unittest.TestCase):
    def setUp(self):
        salida = redirect_stdout(StringIO())
        salida.__enter__()
        self.addCleanup(salida.__exit__, None, None, None)
        self.sistema = SistemaMatricula()
        crear_catalogos(self.sistema)

    def test_clases_y_vacantes_independientes_con_el_mismo_codigo(self):
        s = self.sistema
        crear_clase(s)
        primera = s.registrar_matricula("E1", "G1")
        s.cambiar_periodo(" 2027-i ")
        self.assertEqual(s.periodo, "2027-I")
        self.assertIsNone(s.buscar_clase("G1"))
        self.assertIsNone(s.buscar_matricula(primera.codigo))
        self.assertEqual(s.consultar_matriculas_estudiante("E1"), [])
        crear_clase(s, 2)
        segunda = s.registrar_matricula("E1", "G1")
        self.assertIs(primera.estudiante, segunda.estudiante)
        self.assertIs(primera.clase.curso, segunda.clase.curso)
        self.assertIsNot(primera.clase, segunda.clase)
        self.assertEqual(segunda.clase.vacantes_disponibles(), 1)
        with self.assertRaisesRegex(ValueError, "no encontrada"):
            s.anular_matricula(primera.codigo)
        s.cambiar_periodo("2026-II")
        self.assertEqual(s.listar_matriculas(), [primera])
        self.assertEqual(s.buscar_clase("G1").vacantes_disponibles(), 0)

    def test_notas_del_mismo_curso_y_conservacion_del_historial(self):
        s = self.sistema
        crear_clase(s)
        primera = s.registrar_matricula("E1", "G1")
        s.registrar_nota("E1", "C1", 18)
        s.cambiar_periodo("2027-I")
        with self.assertRaisesRegex(ValueError, "matricula activa"):
            s.registrar_nota("E1", "C1", 14)
        crear_clase(s)
        s.registrar_matricula("E1", "G1")
        s.registrar_nota("E1", "C1", 14)
        self.assertEqual(s.calcular_promedio_estudiante("E1"), (14, 1))
        s.cambiar_periodo("2026-II")
        self.assertTrue(s.anular_matricula(primera.codigo))
        self.assertEqual(s.buscar_nota("E1", "C1").calificacion, 18)
        self.assertEqual(s.buscar_clase("G1").vacantes_disponibles(), 1)
        with self.assertRaisesRegex(ValueError, "matricula activa"):
            s.modificar_nota("E1", "C1", 15)
        s.cambiar_periodo("2027-I")
        self.assertEqual(s.buscar_nota("E1", "C1").calificacion, 14)

    def test_pagos_y_reportes_filtrados(self):
        s = self.sistema
        crear_clase(s)
        s.registrar_matricula("E1", "G1")
        s.registrar_nota("E1", "C1", 20)
        pago = s.registrar_pago("E1", "Matricula", 20)
        s.confirmar_pago(pago.codigo)
        s.cambiar_periodo("2027-I")
        segundo_pago = s.registrar_pago("E1", "Matricula", 30)
        self.assertEqual(s.listar_pagos(), [segundo_pago])
        with self.assertRaisesRegex(ValueError, "Pago no encontrado"):
            s.confirmar_pago(pago.codigo)
        self.assertEqual(s.consultar_deuda("E1"), 30)
        self.assertEqual(s.calcular_ingresos(), (0, 30))
        reporte = s.resumen_general()
        self.assertEqual(reporte["Total de estudiantes"], 1)
        self.assertEqual(reporte["Total de clases"], 0)
        self.assertEqual(reporte["Matriculas activas"], 0)
        self.assertEqual(reporte["Total de notas"], 0)
        self.assertEqual(reporte["Total de pagos"], 1)
        s.cambiar_periodo("2026-II")
        self.assertEqual(s.calcular_ingresos(), (20, 0))
        self.assertEqual(s.resumen_general()["Matriculas activas"], 1)

    def test_integridad_transversal_y_formato_del_periodo(self):
        s = self.sistema
        crear_clase(s)
        s.registrar_matricula("E1", "G1")
        s.cambiar_periodo("2027-II")
        with self.assertRaisesRegex(ValueError, "asociados"):
            s.eliminar_estudiante("E1")
        with self.assertRaisesRegex(ValueError, "clases registradas"):
            s.eliminar_curso("C1")
        with self.assertRaisesRegex(ValueError, "clases asignadas"):
            s.cambiar_estado_docente("D1", "INACTIVO")
        for periodo in ("", "27-I", "2027-III", None):
            with self.subTest(periodo=periodo), self.assertRaises(ValueError):
                s.cambiar_periodo(periodo)
        self.assertEqual(s.periodo, "2027-II")


class PruebasPersistencia(unittest.TestCase):
    def setUp(self):
        carpeta = TemporaryDirectory()
        self.addCleanup(carpeta.cleanup)
        self.ruta = Path(carpeta.name) / "data" / "datos.json"
        salida = redirect_stdout(StringIO())
        salida.__enter__()
        self.addCleanup(salida.__exit__, None, None, None)

    def test_archivo_inexistente_y_guardado_despues_de_cada_cambio(self):
        s = SistemaMatricula(self.ruta)
        self.assertFalse(self.ruta.exists())
        self.assertEqual(s.listar_estudiantes(), [])
        self.assertEqual(s.periodo, "2026-II")
        crear_catalogos(s)
        s.modificar_estudiante("E1", "Ana Maria", "", "", "")
        s.cambiar_estado_docente("D1", "INACTIVO")
        s.cambiar_periodo("2027-I")
        recuperado = SistemaMatricula(self.ruta)
        self.assertEqual(recuperado.periodo, "2027-I")
        self.assertEqual(recuperado.buscar_estudiante("E1").nombres, "Ana Maria")
        self.assertEqual(recuperado.buscar_docente("D1").estado, "INACTIVO")
        recuperado.eliminar_curso("C1")
        recuperado.eliminar_estudiante("E1")
        nuevo = SistemaMatricula(self.ruta)
        self.assertEqual(nuevo.listar_cursos(), [])
        self.assertEqual(nuevo.listar_estudiantes(), [])

    def test_recupera_relaciones_fechas_estados_vacantes_y_contadores(self):
        s = SistemaMatricula(self.ruta)
        crear_catalogos(s)
        crear_clase(s)
        anterior = s.registrar_matricula("E1", "G1")
        s.registrar_nota("E1", "C1", 19)
        s.anular_matricula(anterior.codigo)
        pago_anterior = s.registrar_pago("E1", "Matricula", 45)
        s.confirmar_pago(pago_anterior.codigo)
        s.cambiar_periodo("2027-I")
        crear_clase(s, 2)
        activa = s.registrar_matricula("E1", "G1")
        s.registrar_nota("E1", "C1", 16)
        s.modificar_nota("E1", "C1", 17)
        s.registrar_pago("E1", "Matricula", 50)

        recuperado = SistemaMatricula(self.ruta)
        clase = recuperado.buscar_clase("G1")
        estudiante = recuperado.buscar_estudiante("E1")
        matricula = recuperado.buscar_matricula(activa.codigo)
        self.assertEqual(recuperado.periodo, "2027-I")
        self.assertIs(clase.curso, recuperado.buscar_curso("C1"))
        self.assertIs(clase.docente, recuperado.buscar_docente("D1"))
        self.assertIs(matricula.clase, clase)
        self.assertIs(matricula.estudiante, estudiante)
        self.assertEqual(clase.estudiantes, [estudiante])
        self.assertEqual(clase.vacantes_disponibles(), 1)
        self.assertEqual(matricula.estado, "ACTIVA")
        self.assertEqual(matricula.fecha, activa.fecha)
        self.assertEqual(recuperado.consultar_deuda("E1"), 50)
        self.assertEqual(recuperado.buscar_nota("E1", "C1").calificacion, 17)

        recuperado.cambiar_periodo("2026-II")
        self.assertEqual(recuperado.buscar_matricula(anterior.codigo).estado, "ANULADA")
        self.assertEqual(recuperado.buscar_clase("G1").vacantes_disponibles(), 1)
        nota = recuperado.buscar_nota("E1", "C1")
        self.assertEqual(nota.calificacion, 19)
        self.assertIs(nota.estudiante, estudiante)
        self.assertIs(nota.curso, clase.curso)
        pago = recuperado.listar_pagos()[0]
        self.assertIs(pago.estudiante, estudiante)
        self.assertEqual(pago.estado, "PAGADO")
        self.assertEqual(pago.fecha, pago_anterior.fecha)
        self.assertEqual(recuperado.registrar_matricula("E1", "G1").codigo, "MAT-00003")
        self.assertEqual(recuperado.registrar_pago("E1", "Otro pago", 10).codigo, "PAG-00003")

    def test_archivo_danado_se_conserva(self):
        self.ruta.parent.mkdir()
        for original in (b'{ "cortado": ', b'null', b'{}', b'\xff'):
            with self.subTest(original=original):
                self.ruta.write_bytes(original)
                with self.assertRaisesRegex(ValueError, "Archivo de datos danado"):
                    SistemaMatricula(self.ruta)
                self.assertEqual(self.ruta.read_bytes(), original)

    def test_json_con_referencias_invalidas_o_contadores_repetidos(self):
        s = SistemaMatricula(self.ruta)
        crear_catalogos(s)
        crear_clase(s)
        s.registrar_matricula("E1", "G1")
        original = self.ruta.read_text(encoding="utf-8")
        for campo, valor in (("contador_matriculas", 1), ("estudiantes", [])):
            with self.subTest(campo=campo):
                datos = json.loads(original)
                datos[campo] = valor
                contenido = json.dumps(datos)
                self.ruta.write_text(contenido, encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "Archivo de datos danado"):
                    SistemaMatricula(self.ruta)
                self.assertEqual(self.ruta.read_text(encoding="utf-8"), contenido)

    def test_fallo_de_guardado_conserva_la_ultima_version(self):
        s = SistemaMatricula(self.ruta)
        crear_catalogos(s)
        original = self.ruta.read_bytes()
        with patch.object(Path, "replace", side_effect=OSError("Fallo de escritura")):
            with self.assertRaisesRegex(OSError, "Fallo de escritura"):
                s.cambiar_periodo("2027-I")
        self.assertEqual(self.ruta.read_bytes(), original)
        self.assertEqual(list(self.ruta.parent.iterdir()), [self.ruta])
        s.cambiar_periodo("2027-I")
        self.assertEqual(SistemaMatricula(self.ruta).periodo, "2027-I")
