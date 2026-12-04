
# ============================================================
# CLASE 1: PERSONA
# Representa los datos generales de una persona.
# ============================================================

import re


def texto_obligatorio(valor, campo):
    if not isinstance(valor, str) or not valor.strip():
        raise ValueError(f"{campo}: ingrese un texto obligatorio.")
    return valor.strip()


def validar_ciclo(valor):
    if type(valor) is not int or not 1 <= valor <= 14:
        raise ValueError("El ciclo debe ser un entero entre 1 y 14.")


class Persona:

    def __init__(self, dni, nombres, apellidos, correo, telefono):

        # Atributos privados de la persona.
        self.dni = dni
        self.nombres = nombres
        self.apellidos = apellidos
        self.correo = correo
        self.telefono = telefono

    # Devuelve el DNI de la persona.
    @property
    def dni(self):
        return self.__dni

    # Modifica el DNI de la persona.
    @dni.setter
    def dni(self, valor):
        if isinstance(valor, str) and re.fullmatch(r"[0-9]{8}", valor):
            self.__dni = valor
        else:
            raise ValueError("El DNI debe tener 8 digitos.")

    # Devuelve los nombres.
    @property
    def nombres(self):
        return self.__nombres

    # Modifica los nombres.
    @nombres.setter
    def nombres(self, valor):
        self.__nombres = texto_obligatorio(valor, "Nombres")

    # Devuelve los apellidos.
    @property
    def apellidos(self):
        return self.__apellidos

    # Modifica los apellidos.
    @apellidos.setter
    def apellidos(self, valor):
        self.__apellidos = texto_obligatorio(valor, "Apellidos")

    # Devuelve el correo electronico.
    @property
    def correo(self):
        return self.__correo

    # Modifica el correo electronico.
    @correo.setter
    def correo(self, valor):
        valor = texto_obligatorio(valor, "Correo")
        segmento = r"[A-Za-z0-9!#$%&'*+/=?^_`{|}~-]+"
        usuario = rf"{segmento}(?:\.{segmento})*"
        dominio = r"[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?"
        if not re.fullmatch(rf"{usuario}@{dominio}(?:\.{dominio})+", valor):
            raise ValueError("El correo electronico no es valido.")
        self.__correo = valor

    # Devuelve el telefono.
    @property
    def telefono(self):
        return self.__telefono

    # Modifica el telefono.
    @telefono.setter
    def telefono(self, valor):
        valor = texto_obligatorio(valor, "Telefono")
        if not re.fullmatch(r"\+?[0-9]+(?:[ -][0-9]+)*", valor):
            raise ValueError("El telefono debe contener digitos y puede incluir un prefijo +.")
        self.__telefono = valor

    # Devuelve el nombre completo.
    def nombre_completo(self):
        return self.__nombres + " " + self.__apellidos

    # Muestra la informacion general.
    def mostrar_informacion(self):

        print("DNI:", self.__dni)
        print("Nombres:", self.__nombres)
        print("Apellidos:", self.__apellidos)
        print("Correo:", self.__correo)
        print("Telefono:", self.__telefono)

