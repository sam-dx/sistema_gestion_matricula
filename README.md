# Sistema de Matrícula Universitaria

Proyecto final de Programación Orientada a Objetos. Es una aplicación de consola en Python para gestionar estudiantes, docentes, cursos, clases, matrículas, notas y pagos de una escuela universitaria.

## Funcionalidades

- Registrar y consultar estudiantes, docentes y cursos. Se pueden editar los datos de un estudiante, cambiar el estado de un docente y eliminar estudiantes o cursos sin registros asociados.
- Crear clases por semestre, consultar vacantes, matricular estudiantes y liberar una vacante al anular una matrícula.
- Registrar y modificar notas, calcular promedios y consultar aprobados y desaprobados.
- Registrar y confirmar pagos, consultar deudas y generar reportes de ingresos, vacantes y actividad del semestre.
- Cambiar de periodo mediante la opción **9**. Los catálogos son generales y las clases, matrículas, notas y pagos se consultan por periodo. Se admiten periodos como `2026-I` y `2026-II`.

## Requisitos y ejecución

Usa Python 3.8 o posterior y la biblioteca estándar. La entrega se verificó con Python 3.12.0. Desde la raíz del proyecto ejecuta:

```text
python main.py
```

El periodo inicial es `2026-II` si aún no hay datos. Para probar el flujo académico, registra primero un estudiante, un docente activo y un curso. Después crea una clase, realiza la matrícula y registra una nota en el mismo periodo.

Ejecuta las pruebas desde la misma carpeta:

```text
python -m unittest discover -s tests -v
```

## Estructura

```text
main.py                 Punto de entrada y menú principal
sistema_matricula.py    Coordinación y reglas de negocio
persistencia.py        Guardado y reconstrucción de registros JSON
modelos/               Ocho clases de dominio y validación del periodo
menus/                 Ocho submenús y funciones de presentación compartidas
tests/                 Pruebas automatizadas
docs/                  UML editable y resumen técnico
data/datos.json         Datos locales creados al guardar
```

## Clases principales

| Clase | Responsabilidad |
|---|---|
| `Persona` | Valida y conserva los datos personales comunes. |
| `Estudiante` | Representa el código universitario, la carrera, el ciclo y el estado del estudiante. |
| `Docente` | Representa el código, la especialidad y el estado del docente. |
| `Curso` | Describe una asignatura, sus créditos y su ciclo recomendado. |
| `Clase` | Representa un grupo de un curso en un periodo y administra su capacidad y vacantes. |
| `Matricula` | Vincula al estudiante con una clase y coordina la ocupación o liberación de la vacante. |
| `Nota` | Conserva y valida una calificación del estudiante en un curso y periodo. |
| `Pago` | Registra el concepto, el monto y la confirmación del pago de un estudiante en un periodo. |
| `SistemaMatricula` | Coordina las operaciones, los catálogos, el periodo seleccionado y el guardado. |

## Los cuatro pilares de POO

- **Encapsulación.** `Persona` almacena el DNI en `__dni` y lo valida mediante la propiedad `dni`. `Clase.estudiantes` devuelve una copia de la lista para proteger la colección interna.
- **Abstracción.** `SistemaMatricula.registrar_matricula()` ofrece una sola operación al menú. El coordinador comprueba las referencias, los duplicados y las vacantes y delega el cambio de estado a `Matricula`.
- **Herencia.** `Estudiante` y `Docente` heredan de `Persona` y llaman a `super().__init__()` para reutilizar la inicialización y las validaciones comunes.
- **Polimorfismo.** `Estudiante` y `Docente` redefinen `mostrar_informacion()`. La función `mostrar_registros()` de `menus/comun.py` invoca el mismo método para cada objeto y Python selecciona la implementación correspondiente.

## Almacenamiento JSON

Después de cada cambio se guarda `data/datos.json`, relativo a la carpeta desde la que se ejecuta el programa. El archivo conserva el periodo elegido, los catálogos, los registros por semestre, los estados, las fechas de matrículas y pagos y los contadores. En el siguiente arranque se reconstruyen las relaciones a partir de los códigos. La lista de ocupantes de cada clase se reconstruye solo con las matrículas activas.

Si el archivo falta, el sistema comienza vacío. Si está dañado, el arranque muestra el error y conserva el archivo. Si falla un guardado, el programa informa que los cambios siguen en memoria y conserva la última versión escrita. Git ignora los datos locales y los archivos temporales del guardado.

El [diagrama de clases editable](docs/diagrama_clases.puml) y el [resumen técnico](docs/resumen_tecnico.md) están en `docs/`.
