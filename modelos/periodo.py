"""Formato de los semestres que maneja el sistema."""

import re


PERIODO_INICIAL = "2026-II"


def validar_periodo(valor):
    if isinstance(valor, str):
        periodo = valor.strip().upper()
        if re.fullmatch(r"[0-9]{4}-(I|II)", periodo):
            return periodo
    raise ValueError("Ingrese un periodo con formato AAAA-I o AAAA-II.")
