# Resumen técnico del Sistema de Matrícula Universitaria

## Requisitos funcionales implementados

| Área | Operaciones disponibles |
|---|---|
| Estudiantes | Registrar, buscar por código o DNI, listar, modificar nombres, apellidos, correo y teléfono, y eliminar sin dependencias. |
| Docentes | Registrar, buscar, listar, activar y desactivar con control de clases asignadas. |
| Cursos | Registrar, buscar, listar y eliminar sin dependencias. |
| Clases | Registrar por semestre, buscar, listar, consultar vacantes y listar estudiantes matriculados. |
| Matrículas | Registrar, buscar, listar, anular y consultar el historial del estudiante en el periodo seleccionado. |
| Notas | Registrar, listar, consultar por estudiante, modificar, calcular el promedio aritmético y reportar aprobados o desaprobados. |
| Pagos | Registrar, confirmar, listar, calcular deuda pendiente y reportar ingresos y montos pendientes. |
| Reportes | Presentar el resumen general, las vacantes, los resultados académicos y los ingresos. El resumen combina totales de catálogos generales con totales operativos del semestre seleccionado. |
| Periodos y almacenamiento | Cambiar el semestre seleccionado y volver a semestres anteriores. Guardar los cambios y recuperar registros, referencias, estados, fechas y contadores al reiniciar. |

## Requisitos no funcionales verificados

- **Ejecución reproducible.** Una copia nueva del commit del código, extraída con `git archive`, arrancó con `python main.py` y ejecutó las 22 pruebas con Python 3.12.0, sin instalar dependencias de Python.
- **Organización.** El punto de entrada, los ocho menús, los ocho modelos de dominio, el coordinador y la persistencia residen en módulos separados. El sistema tiene nueve clases principales.
- **Recuperación de datos.** El guardado escribe primero un archivo temporal y después reemplaza el JSON. Las pruebas comprobaron que un fallo al reemplazarlo conserva la última versión y que un archivo dañado se mantiene intacto.
- **Datos de prueba aislados.** Las pruebas de persistencia y la demostración usan directorios temporales. El repositorio ignora el JSON local, sus archivos temporales y los bytecodes de Python.

## Reglas de negocio

- El DNI tiene ocho dígitos ASCII y es único dentro de cada catálogo de personas. El correo y el teléfono se validan por formato. Los códigos y los demás textos obligatorios se recortan y deben contener datos. Los ciclos son enteros de 1 a 14, los créditos son mayores que 0 y hasta 10, y la capacidad de una clase es un entero positivo.
- Estudiantes, docentes y cursos son catálogos generales. El periodo tiene formato `AAAA-I` o `AAAA-II`. Una clase se identifica por su periodo y código. Matrículas, notas y pagos se consultan por periodo. Los códigos de matrícula y pago se generan con contadores globales.
- Para crear una clase se requiere un curso registrado y un docente activo. Para matricular se requiere un estudiante activo, una clase del semestre seleccionado y una vacante. Se rechaza una segunda matrícula activa en la misma clase. Anular libera una vacante, y repetir la anulación se rechaza.
- La nota es única por estudiante, curso y periodo. Para registrarla o editarla se necesita una matrícula activa del curso en ese periodo. La anulación conserva las notas existentes. La nota está entre 0 y 20 y la aprobación empieza en 11.
- Cada pago tiene un concepto y un monto positivo y finito. Solo puede confirmarse una vez. La deuda suma los pagos pendientes del estudiante en el periodo seleccionado. Los ingresos suman los pagos confirmados de ese periodo.
- Las restricciones de eliminación revisan todos los semestres. Un estudiante con matrículas, notas o pagos no se puede eliminar. Un curso con clases o notas tampoco. Un docente con clases asignadas no se puede desactivar.

## Estructura y POO

`main.py` arranca el sistema y el menú principal. `menus/` contiene la interfaz de consola. `sistema_matricula.py` coordina las operaciones. `modelos/` contiene las entidades y el validador de periodo. `persistencia.py` transforma los objetos en JSON y reconstruye sus relaciones. `tests/` contiene la suite, `docs/` la documentación y `data/datos.json` se crea localmente al guardar.

| Pilar | Aplicación en el código |
|---|---|
| Encapsulación | [`modelos/persona.py`](../modelos/persona.py), propiedades `dni` y `correo`. Los setters validan antes de cambiar los atributos privados. [`modelos/clase.py`](../modelos/clase.py), propiedad `estudiantes`, devuelve una copia. |
| Abstracción | [`sistema_matricula.py`](../sistema_matricula.py), `registrar_matricula()`, reúne las comprobaciones y delega la ocupación a `Matricula.cambiar_estado()`. El menú puede solicitar la operación con los códigos. |
| Herencia | [`modelos/estudiante.py`](../modelos/estudiante.py) y [`modelos/docente.py`](../modelos/docente.py), constructores con `super().__init__()`, reutilizan los datos y validaciones de `Persona`. |
| Polimorfismo | [`menus/comun.py`](../menus/comun.py), `mostrar_registros()`, invoca `mostrar_informacion()` sobre cada objeto. `Estudiante` y `Docente` redefinen el método de `Persona` para incluir sus datos propios. |

## Resultados de verificación

- `python -m unittest discover -s tests -v` dio **22 pruebas aprobadas** en el árbol de trabajo y en la copia limpia. Son 13 pruebas de validación e integridad y 9 de periodos y persistencia.
- Se ejecutaron operaciones en los ocho submenús desde una copia limpia. Un segundo proceso recuperó dos semestres, mantuvo vacantes independientes y conservó una nota histórica y un pago confirmado. Los siguientes códigos generados fueron `MAT-00003` y `PAG-00003`.

## Limitaciones

- La aplicación es local y de consola. No implementa autenticación ni acceso concurrente al mismo JSON. Abrir dos instancias sobre el mismo archivo puede provocar que la última escritura reemplace los cambios de la otra.
- El JSON es legible y contiene los datos ingresados, incluidos los datos personales. No tiene cifrado ni recuperación automática de un archivo dañado.
- La validación de correo y teléfono comprueba el formato. No verifica que la dirección o el número existan. Los pagos son registros administrativos y no se conectan a una pasarela ni usan una referencia bancaria para deduplicar transacciones.
- Una vez que hay una nota para un estudiante, curso y semestre, una nueva matrícula del mismo curso en ese semestre conserva ese registro. El sistema no lleva un expediente de intentos de calificación separados dentro de un mismo semestre.

## Líneas por archivo Python

Conteo de líneas físicas, incluidas las líneas en blanco y los comentarios.

| Archivo | Líneas |
|---|---:|
| `main.py` | 79 |
| `sistema_matricula.py` | 380 |
| `persistencia.py` | 166 |
| `menus/__init__.py` | 1 |
| `menus/clases.py` | 91 |
| `menus/comun.py` | 24 |
| `menus/cursos.py` | 62 |
| `menus/docentes.py` | 77 |
| `menus/estudiantes.py` | 97 |
| `menus/matriculas.py` | 78 |
| `menus/notas.py` | 101 |
| `menus/pagos.py` | 73 |
| `menus/reportes.py` | 86 |
| `modelos/__init__.py` | 1 |
| `modelos/clase.py` | 151 |
| `modelos/curso.py` | 46 |
| `modelos/docente.py` | 65 |
| `modelos/estudiante.py` | 80 |
| `modelos/matricula.py` | 98 |
| `modelos/nota.py` | 84 |
| `modelos/pago.py` | 94 |
| `modelos/periodo.py` | 14 |
| `modelos/persona.py` | 106 |
| `tests/test_periodos_persistencia.py` | 226 |
| `tests/test_sistema_matricula.py` | 237 |
| **Total** | **2517** |
