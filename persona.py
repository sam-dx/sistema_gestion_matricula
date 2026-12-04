
# ============================================================
# CLASE 1: PERSONA
# Representa los datos generales de una persona.
# ============================================================

class Persona:

    def __init__(self, dni, nombres, apellidos, correo, telefono):

        # Atributos privados de la persona.
        self.__dni = dni
        self.__nombres = nombres
        self.__apellidos = apellidos
        self.__correo = correo
        self.__telefono = telefono

    # Devuelve el DNI de la persona.
    @property
    def dni(self):
        return self.__dni

    # Modifica el DNI de la persona.
    @dni.setter
    def dni(self, valor):
        if valor.isdigit() and len(valor) == 8:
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
        if valor.strip():
            self.__nombres = valor
        else:
            raise ValueError("Los nombres no pueden estar vacios.")

    # Devuelve los apellidos.
    @property
    def apellidos(self):
        return self.__apellidos

    # Modifica los apellidos.
    @apellidos.setter
    def apellidos(self, valor):
        if valor.strip():
            self.__apellidos = valor
        else:
            raise ValueError("Los apellidos no pueden estar vacios.")

    # Devuelve el correo electronico.
    @property
    def correo(self):
        return self.__correo

    # Modifica el correo electronico.
    @correo.setter
    def correo(self, valor):
        if "@" in valor and "." in valor:
            self.__correo = valor
        else:
            raise ValueError("El correo electronico no es valido.")

    # Devuelve el telefono.
    @property
    def telefono(self):
        return self.__telefono

    # Modifica el telefono.
    @telefono.setter
    def telefono(self, valor):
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

