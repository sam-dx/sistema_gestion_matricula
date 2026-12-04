"""Guarda registros JSON y reconstruye los objetos a partir de sus codigos."""

import json
from datetime import datetime
from pathlib import Path
from tempfile import NamedTemporaryFile

from modelos.clase import Clase
from modelos.curso import Curso
from modelos.docente import Docente
from modelos.estudiante import Estudiante
from modelos.matricula import Matricula
from modelos.nota import Nota
from modelos.pago import Pago
from modelos.periodo import validar_periodo


def _campos(objeto, *nombres):
    return {nombre: getattr(objeto, nombre) for nombre in nombres}


def guardar_datos(ruta, registros):
    campos_persona = ("dni", "nombres", "apellidos", "correo", "telefono", "estado")
    datos = {
        "periodo": registros["periodo"],
        "contador_matriculas": registros["contador_matriculas"],
        "contador_pagos": registros["contador_pagos"],
        "estudiantes": [
            _campos(e, *campos_persona, "codigo", "carrera", "ciclo")
            for e in registros["estudiantes"].values()
        ],
        "docentes": [
            _campos(d, *campos_persona, "codigo_docente", "especialidad")
            for d in registros["docentes"].values()
        ],
        "cursos": [
            _campos(c, "codigo", "nombre", "creditos", "ciclo")
            for c in registros["cursos"].values()
        ],
        "clases": [
            dict(_campos(c, "codigo", "capacidad", "horario", "aula", "periodo"),
                 curso=c.curso.codigo, docente=c.docente.codigo_docente)
            for c in registros["clases"].values()
        ],
        "matriculas": [
            dict(_campos(m, "codigo", "periodo", "estado"), estudiante=m.estudiante.codigo,
                 clase=m.clase.codigo, fecha=m.fecha.isoformat())
            for m in registros["matriculas"]
        ],
        "notas": [
            dict(_campos(n, "calificacion", "periodo"),
                 estudiante=n.estudiante.codigo, curso=n.curso.codigo)
            for n in registros["notas"]
        ],
        "pagos": [
            dict(_campos(p, "codigo", "concepto", "monto", "periodo", "estado"),
                 estudiante=p.estudiante.codigo, fecha=p.fecha.isoformat())
            for p in registros["pagos"]
        ],
    }

    ruta = Path(ruta)
    ruta.parent.mkdir(parents=True, exist_ok=True)
    # El JSON anterior se reemplaza cuando el nuevo ya se escribio completo.
    temporal = None
    try:
        with NamedTemporaryFile(mode="w", encoding="utf-8", dir=ruta.parent,
                                prefix=".datos-", suffix=".tmp", delete=False) as archivo:
            temporal = Path(archivo.name)
            json.dump(datos, archivo, ensure_ascii=False, indent=2, allow_nan=False)
            archivo.write("\n")
        temporal.replace(ruta)
    finally:
        if temporal is not None:
            temporal.unlink(missing_ok=True)


def _indexar(objetos, clave):
    indice = {}
    for objeto in objetos:
        identificador = clave(objeto)
        if identificador in indice:
            raise ValueError(f"Registro duplicado: {identificador}.")
        indice[identificador] = objeto
    return indice


def _restaurar_persona(modelo, fila):
    datos = fila.copy()
    estado = datos.pop("estado")
    persona = modelo(**datos)
    persona.estado = estado
    return persona


def _validar_contador(valor, prefijo, registros):
    if type(valor) is not int or valor < 1:
        raise ValueError(f"Contador invalido para {prefijo}.")
    for registro in registros:
        numero = int(registro.codigo.split("-")[-1])
        if not 0 < numero < valor or registro.codigo != f"{prefijo}-{numero:05d}":
            raise ValueError(f"Codigo o contador invalido para {registro.codigo}.")
    return valor


def _reconstruir(datos):
    if not isinstance(datos, dict) or any(not isinstance(datos[clave], list) for clave in (
        "estudiantes", "docentes", "cursos", "clases", "matriculas", "notas", "pagos"
    )):
        raise ValueError("Se esperaban listas de registros.")
    periodo = validar_periodo(datos["periodo"])
    estudiantes = _indexar((_restaurar_persona(Estudiante, e) for e in datos["estudiantes"]),
                          lambda e: e.codigo)
    docentes = _indexar((_restaurar_persona(Docente, d) for d in datos["docentes"]),
                       lambda d: d.codigo_docente)
    _indexar(estudiantes.values(), lambda e: e.dni)
    _indexar(docentes.values(), lambda d: d.dni)
    cursos = _indexar((Curso(**c) for c in datos["cursos"]), lambda c: c.codigo)
    clases = _indexar((
        Clase(c["codigo"], cursos[c["curso"]], docentes[c["docente"]],
              c["capacidad"], c["horario"], c["aula"], c["periodo"])
        for c in datos["clases"]
    ), lambda c: (c.periodo, c.codigo))
    matriculas = _indexar((
        Matricula(m["codigo"], estudiantes[m["estudiante"]],
                  clases[validar_periodo(m["periodo"]), m["clase"]], m["periodo"],
                  fecha=datetime.fromisoformat(m["fecha"]), estado=m["estado"])
        for m in datos["matriculas"]
    ), lambda m: m.codigo)
    historial = {
        (m.periodo, m.estudiante.codigo, m.clase.curso.codigo)
        for m in matriculas.values() if m.estado in ("ACTIVA", "ANULADA")
    }
    notas = _indexar((
        Nota(estudiantes[n["estudiante"]], cursos[n["curso"]], n["calificacion"], n["periodo"])
        for n in datos["notas"]
    ), lambda n: (n.periodo, n.estudiante.codigo, n.curso.codigo))
    if not notas.keys() <= historial:
        raise ValueError("Hay notas sin historial de matricula en su periodo.")
    pagos = _indexar((
        Pago(p["codigo"], estudiantes[p["estudiante"]], p["concepto"], p["monto"], p["periodo"],
             fecha=datetime.fromisoformat(p["fecha"]), estado=p["estado"])
        for p in datos["pagos"]
    ), lambda p: p.codigo)
    return {
        "periodo": periodo,
        "estudiantes": estudiantes,
        "docentes": docentes,
        "cursos": cursos,
        "clases": clases,
        "matriculas": list(matriculas.values()),
        "notas": list(notas.values()),
        "pagos": list(pagos.values()),
        "contador_matriculas": _validar_contador(datos["contador_matriculas"], "MAT", matriculas.values()),
        "contador_pagos": _validar_contador(datos["contador_pagos"], "PAG", pagos.values()),
    }


def cargar_datos(ruta):
    try:
        with Path(ruta).open(encoding="utf-8") as archivo:
            return _reconstruir(json.load(archivo))
    except FileNotFoundError:
        return None
    except (ValueError, TypeError, KeyError, AttributeError, RecursionError) as error:
        raise ValueError(f"Archivo de datos danado ({ruta}): {error}") from error
