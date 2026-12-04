import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from menus import clases, cursos, docentes, estudiantes, matriculas, notas, pagos
from menus.comun import ejecutar_opcion
from modelos.clase import Clase
from modelos.curso import Curso
from modelos.docente import Docente
from modelos.estudiante import Estudiante
from modelos.matricula import Matricula
from modelos.nota import Nota
from modelos.pago import Pago
from modelos.persona import Persona
from sistema_matricula import SistemaMatricula


PERSONA = ('01234567', 'Ana', 'Perez', 'ana@example.edu.pe', '987654321')
NO_FINITOS = (float('nan'), float('inf'), float('-inf'))


class PruebasModelos(unittest.TestCase):
    def setUp(self):
        self.estudiante = Estudiante(*PERSONA, 'E1', 'Sistemas', 1)
        self.docente = Docente(*PERSONA, 'D1', 'Programacion')
        self.curso = Curso('C1', 'POO', 10, 14)
        self.clase = Clase('G1', self.curso, self.docente, 1, 'Lunes', 'A1')

    def test_persona_valida_en_constructor_y_setters(self):
        persona = Persona(*PERSONA)
        persona.telefono = '+51 987-654-321'
        self.assertEqual(persona.telefono, '+51 987-654-321')
        casos = {
            'dni': ('1234567', '１２３４５６７８', 12345678),
            'nombres': (' ', None),
            'apellidos': ('', None),
            'correo': ('a@.', 'a@@example.com', 'a b@example.com', 'a@example', None),
            'telefono': ('', 'abc', '++51', 987654321),
        }
        for indice, (campo, invalidos) in enumerate(casos.items()):
            for valor in invalidos:
                with self.subTest(campo=campo, valor=valor):
                    previo = getattr(persona, campo)
                    datos = list(PERSONA)
                    datos[indice] = valor
                    with self.assertRaises(ValueError):
                        Persona(*datos)
                    with self.assertRaises(ValueError):
                        setattr(persona, campo, valor)
                    self.assertEqual(getattr(persona, campo), previo)

    def test_ciclos_y_creditos(self):
        self.estudiante.actualizar_ciclo(14)
        self.assertEqual(self.estudiante.ciclo, 14)
        self.assertEqual(Curso('C2', 'POO', 0.5, 1).creditos, 0.5)
        for valor in (0, 15, 1.5, True, '1', *NO_FINITOS):
            with self.subTest(ciclo=valor):
                with self.assertRaises(ValueError):
                    Estudiante(*PERSONA, 'E1', 'Sistemas', valor)
                with self.assertRaises(ValueError):
                    self.estudiante.actualizar_ciclo(valor)
                with self.assertRaises(ValueError):
                    Curso('C1', 'POO', 10, valor)
        for valor in (0, -1, 10.01, True, '5', *NO_FINITOS):
            with self.subTest(creditos=valor), self.assertRaises(ValueError):
                Curso('C1', 'POO', valor, 1)

    def test_campos_obligatorios_y_asociaciones(self):
        casos = (
            (Estudiante, (*PERSONA, ' ', 'Sistemas', 1)),
            (Estudiante, (*PERSONA, 'E1', '', 1)),
            (Docente, (*PERSONA, None, 'Programacion')),
            (Docente, (*PERSONA, 'D1', ' ')),
            (Curso, ('C1', '', 10, 1)),
            (Curso, (123, 'POO', 10, 1)),
            (Clase, ('G1', self.curso, self.docente, 1, '', 'A1')),
            (Clase, ('G1', self.curso, self.docente, 1, 'Lunes', ' ')),
            (Clase, ('G1', None, self.docente, 1, 'Lunes', 'A1')),
            (Clase, ('G1', self.curso, None, 1, 'Lunes', 'A1')),
            (Matricula, (' ', self.estudiante, self.clase, '2026-II')),
            (Matricula, ('M1', None, self.clase, '2026-II')),
            (Matricula, ('M1', self.estudiante, None, '2026-II')),
            (Matricula, ('M1', self.estudiante, self.clase, ' ')),
            (Nota, (None, self.curso, 10)),
            (Nota, (self.estudiante, None, 10)),
            (Pago, ('', self.estudiante, 'Matricula', 1)),
            (Pago, ('P1', None, 'Matricula', 1)),
            (Pago, ('P1', self.estudiante, ' ', 1)),
        )
        for modelo, datos in casos:
            with self.subTest(modelo=modelo.__name__, datos=datos):
                with self.assertRaises(ValueError):
                    modelo(*datos)

    def test_capacidad_y_docente_activo(self):
        for valor in (0, -1, 1.5, True, '1', *NO_FINITOS):
            with self.subTest(capacidad=valor), self.assertRaises(ValueError):
                Clase('G1', self.curso, self.docente, valor, 'Lunes', 'A1')
        self.docente.estado = 'INACTIVO'
        with self.assertRaises(ValueError):
            Clase('G2', self.curso, self.docente, 1, 'Lunes', 'A1')
        for persona in (self.docente, self.estudiante):
            with self.assertRaises(ValueError):
                persona.estado = 'INVALIDO'

    def test_calificaciones_limite_y_actualizacion_invalida(self):
        nota = Nota(self.estudiante, self.curso, 0)
        self.assertFalse(nota.esta_aprobado())
        nota.actualizar_calificacion(11)
        self.assertTrue(nota.esta_aprobado())
        nota.actualizar_calificacion(20)
        for valor in (-0.01, 20.01, True, '10', *NO_FINITOS):
            with self.subTest(calificacion=valor):
                with self.assertRaises(ValueError):
                    Nota(self.estudiante, self.curso, valor)
                with self.assertRaises(ValueError):
                    nota.actualizar_calificacion(valor)
                self.assertEqual(nota.calificacion, 20)

    def test_monto_y_confirmacion_repetida(self):
        for valor in (0, -1, True, '10', 10**400, *NO_FINITOS):
            with self.subTest(monto=valor), self.assertRaises(ValueError):
                Pago('P1', self.estudiante, 'Matricula', valor)
        pago = Pago('P1', self.estudiante, 'Matricula', 0.01)
        salida = StringIO()
        with redirect_stdout(salida):
            pago.confirmar_pago()
            pago.confirmar_pago()
        self.assertEqual(pago.estado, 'PAGADO')
        self.assertEqual(salida.getvalue().count('Pago registrado correctamente.'), 1)

    def test_transiciones_de_matricula_y_vacantes(self):
        primera = Matricula('M1', self.estudiante, self.clase, '2026-II')
        otro = Estudiante('01234568', *PERSONA[1:], 'E2', 'Sistemas', 1)
        segunda = Matricula('M2', otro, self.clase, '2026-II')
        with redirect_stdout(StringIO()):
            otro.estado = 'INACTIVO'
            self.assertFalse(segunda.cambiar_estado('ACTIVA'))
            otro.estado = 'ACTIVO'
            self.assertTrue(primera.cambiar_estado('ACTIVA'))
            self.assertFalse(primera.cambiar_estado('ACTIVA'))
            self.assertFalse(primera.cambiar_estado('PENDIENTE'))
            self.assertFalse(segunda.cambiar_estado('ACTIVA'))
            self.assertEqual(self.clase.vacantes_disponibles(), 0)
            self.assertEqual(segunda.estado, 'PENDIENTE')
            self.assertTrue(primera.cambiar_estado('ANULADA'))
            self.assertEqual(self.clase.vacantes_disponibles(), 1)
            self.assertTrue(segunda.cambiar_estado('ACTIVA'))
            self.assertFalse(primera.cambiar_estado('ANULADA'))
            self.assertFalse(primera.cambiar_estado('ACTIVA'))
        self.assertEqual(self.clase.estudiantes, [otro])


class PruebasSistema(unittest.TestCase):
    def setUp(self):
        self.sistema = SistemaMatricula()
        self.alta_estudiante()

    def ejecutar(self, operacion, *entradas):
        salida = StringIO()
        with patch('builtins.input', side_effect=entradas), redirect_stdout(salida):
            ejecutar_opcion(operacion, self.sistema)
        return salida.getvalue()

    def alta_estudiante(self, dni='01234567', codigo='E1'):
        return self.ejecutar(estudiantes.registrar_estudiante, dni, codigo, *PERSONA[1:], 'Sistemas', '1')

    def alta_clase(self):
        self.ejecutar(docentes.registrar_docente, '12345678', 'D1', *PERSONA[1:], 'POO')
        self.ejecutar(cursos.registrar_curso, 'C1', 'POO', '4', '1')
        self.ejecutar(clases.registrar_clase, 'G1', 'C1', 'D1', '1', 'Lunes', 'A1')

    def test_duplicados_en_catalogos(self):
        self.assertIn('codigo universitario ya existe', self.alta_estudiante('11111111'))
        self.assertIn('estudiante con ese DNI', self.alta_estudiante(codigo='E2'))
        self.alta_clase()
        self.assertIn('docente ya existe', self.ejecutar(docentes.registrar_docente, '11111111', 'D1'))
        self.assertIn('docente con ese DNI', self.ejecutar(docentes.registrar_docente, '12345678', 'D2'))
        self.assertIn('curso ya existe', self.ejecutar(cursos.registrar_curso, 'C1'))
        self.assertIn('clase ya existe', self.ejecutar(clases.registrar_clase, 'G1'))

    def test_modificacion_invalida_no_se_guarda_parcialmente(self):
        self.assertIn('Error:', self.ejecutar(estudiantes.modificar_estudiante, 'E1', 'Eva', '', '', 'abc'))
        self.assertIn('Nombres: Ana', self.ejecutar(estudiantes.buscar_estudiante, 'E1'))
        self.assertIn('actualizados', self.ejecutar(estudiantes.modificar_estudiante, 'E1', 'Eva', '', '', ''))
        self.assertIn('Nombres: Eva', self.ejecutar(estudiantes.buscar_estudiante, 'E1'))

    def test_matricula_valida_duplicada_llena_y_anulacion(self):
        self.alta_clase()
        self.alta_estudiante('01234568', 'E2')
        operacion = matriculas.registrar_matricula
        self.assertIn('estudiante no existe', self.ejecutar(operacion, 'X'))
        self.assertIn('clase no existe', self.ejecutar(operacion, 'E1', 'X'))
        self.assertIn('MAT-00001', self.ejecutar(operacion, 'E1', 'G1'))
        self.assertIn('ya esta matriculado', self.ejecutar(operacion, 'E1', 'G1'))
        self.assertIn('No hay vacantes', self.ejecutar(operacion, 'E2', 'G1'))
        self.assertIn('anulada correctamente', self.ejecutar(matriculas.anular_matricula, 'MAT-00001'))
        self.assertIn('Vacantes disponibles: 1', self.ejecutar(clases.consultar_vacantes, 'G1'))
        self.assertIn('MAT-00002', self.ejecutar(operacion, 'E2', 'G1'))
        self.assertIn('no esta activa', self.ejecutar(matriculas.anular_matricula, 'MAT-00001'))
        self.assertIn('Vacantes disponibles: 0', self.ejecutar(clases.consultar_vacantes, 'G1'))
        self.assertIn('No se puede eliminar', self.ejecutar(estudiantes.eliminar_estudiante, 'E1'))

    def test_eliminaciones_y_dependencias(self):
        self.assertIn('eliminado correctamente', self.ejecutar(estudiantes.eliminar_estudiante, 'E1'))
        self.alta_estudiante()
        self.assertIn('Error:', self.ejecutar(pagos.registrar_pago, 'E1', 'Matricula', 'inf'))
        self.assertIn('PAG-00001', self.ejecutar(pagos.registrar_pago, 'E1', 'Matricula', '0.01'))
        self.assertIn('No se puede eliminar', self.ejecutar(estudiantes.eliminar_estudiante, 'E1'))
        self.assertIn('registrado correctamente', self.ejecutar(pagos.confirmar_pago, 'PAG-00001'))
        self.assertIn('ya fue confirmado', self.ejecutar(pagos.confirmar_pago, 'PAG-00001'))
        self.assertIn('No se puede eliminar', self.ejecutar(estudiantes.eliminar_estudiante, 'E1'))
        self.alta_clase()
        self.assertIn('clases registradas', self.ejecutar(cursos.eliminar_curso, 'C1'))
        self.assertIn('clases asignadas', self.ejecutar(docentes.cambiar_estado_docente, 'D1', '2'))
        self.ejecutar(cursos.registrar_curso, 'C2', 'Libre', '1', '14')
        self.assertIn('eliminado correctamente', self.ejecutar(cursos.eliminar_curso, 'C2'))

    def test_notas_exigen_matricula_y_no_se_duplican(self):
        self.alta_clase()
        self.assertIn('no tiene una matricula activa', self.ejecutar(notas.registrar_nota, 'E1', 'C1'))
        self.ejecutar(matriculas.registrar_matricula, 'E1', 'G1')
        self.assertIn('Error:', self.ejecutar(notas.registrar_nota, 'E1', 'C1', 'nan'))
        self.assertIn('registrada correctamente', self.ejecutar(notas.registrar_nota, 'E1', 'C1', '20'))
        self.assertIn('Ya existe una nota', self.ejecutar(notas.registrar_nota, 'E1', 'C1'))
        self.assertIn('Error:', self.ejecutar(notas.modificar_nota, 'E1', 'C1', '21'))
        self.assertIn('Promedio: 20.0', self.ejecutar(notas.calcular_promedio_estudiante, 'E1'))

    def test_entradas_invalidas_no_registran_entidades(self):
        self.assertIn('debe contener 8 digitos', self.alta_estudiante('１２３４５６７８', 'E2'))
        self.assertIn('entero', self.ejecutar(estudiantes.registrar_estudiante, '12345678', 'E2', *PERSONA[1:], 'Sistemas', '1.5'))
        self.assertIn('Error:', self.ejecutar(cursos.registrar_curso, 'C2', 'POO', 'nan', '1'))
        self.assertIn('Curso no encontrado', self.ejecutar(cursos.buscar_curso, 'C2'))
        self.alta_clase()
        self.assertIn('Error:', self.ejecutar(clases.registrar_clase, 'G2', 'C1', 'D1', 'texto'))
        self.assertIn('Clase no encontrada', self.ejecutar(clases.buscar_clase, 'G2'))
