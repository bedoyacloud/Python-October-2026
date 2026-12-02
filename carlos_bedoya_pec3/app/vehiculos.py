"""Clases que representan los vehículos de la flota."""


class Vehiculo:
    """Clase base de cualquier vehículo de la flota.

    Attributes:
        matricula (str): Matrícula del vehículo (solo lectura).
        modelo (str): Modelo del vehículo (solo lectura).
    """

    def __init__(self, matricula: str, modelo: str) -> None:
        """Crea un vehículo con matrícula y modelo.

        Args:
            matricula (str): Matrícula del vehículo.
            modelo (str): Modelo del vehículo.
        """
        self.__matricula = matricula
        self.__modelo = modelo

    @property
    def matricula(self) -> str:
        """Devuelve la matrícula del vehículo."""
        return self.__matricula

    @property
    def modelo(self) -> str:
        """Devuelve el modelo del vehículo."""
        return self.__modelo

    @property
    def tipo(self) -> str:
        """Devuelve el tipo de vehículo (las subclases lo sobrescriben)."""
        return "Vehiculo"

    def __str__(self) -> str:
        """Devuelve el vehículo como texto para mostrarlo por pantalla."""
        return f"{self.tipo} - {self.matricula} - {self.modelo}"


class Coche(Vehiculo):
    """Vehículo de tipo coche."""

    @property
    def tipo(self) -> str:
        """Devuelve el tipo de vehículo: 'Coche'."""
        return "Coche"


class Moto(Vehiculo):
    """Vehículo de tipo moto."""

    @property
    def tipo(self) -> str:
        """Devuelve el tipo de vehículo: 'Moto'."""
        return "Moto"
