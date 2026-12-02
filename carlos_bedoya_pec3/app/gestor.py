"""Clase que administra la flota y las reservas."""

from datetime import datetime

from app.persistencia import (
    cargar_vehiculos,
    guardar_vehiculos,
    cargar_reservas,
    guardar_reservas,
)
from app.vehiculos import Coche, Moto


class GestorSistema:
    """Gestiona la lista de vehículos y la lista de reservas.

    Al crearse, carga los datos de los archivos. Cada cambio se guarda
    de inmediato en ellos.
    """

    def __init__(self, ruta_vehiculos: str, ruta_reservas: str) -> None:
        """Carga la flota y las reservas desde sus archivos.

        Args:
            ruta_vehiculos (str): Ruta del archivo de la flota.
            ruta_reservas (str): Ruta del archivo de reservas.
        """
        self.__ruta_vehiculos = ruta_vehiculos
        self.__ruta_reservas = ruta_reservas
        self.__vehiculos = cargar_vehiculos(ruta_vehiculos)
        self.__reservas = cargar_reservas(ruta_reservas)

    @property
    def vehiculos(self) -> list:
        """Devuelve la lista de vehículos."""
        return self.__vehiculos

    @property
    def reservas(self) -> list:
        """Devuelve la lista de reservas como tuplas (matricula, fecha)."""
        return self.__reservas

    def añadir_vehiculo(self, tipo: str, matricula: str, modelo: str) -> None:
        """Añade un vehículo a la flota y guarda el archivo.

        Args:
            tipo (str): "coche" o "moto".
            matricula (str): Matrícula del vehículo.
            modelo (str): Modelo del vehículo.

        Raises:
            ValueError: Si el tipo no es válido o la matrícula ya existe.
        """
        matricula = matricula.upper()
        if self.__buscar(matricula) is not None:
            raise ValueError(f"Ya existe un vehículo con la matrícula {matricula}.")

        if tipo.lower() == "coche":
            self.__vehiculos.append(Coche(matricula, modelo))
        elif tipo.lower() == "moto":
            self.__vehiculos.append(Moto(matricula, modelo))
        else:
            raise ValueError("El tipo debe ser 'coche' o 'moto'.")

        guardar_vehiculos(self.__ruta_vehiculos, self.__vehiculos)

    def reservar_vehiculo(self, matricula: str, fecha: str) -> None:
        """Reserva un vehículo para una fecha y guarda el archivo.

        Args:
            matricula (str): Matrícula de un vehículo existente.
            fecha (str): Fecha con formato AAAA-MM-DD.

        Raises:
            ValueError: Si la fecha es inválida, la matrícula no existe
                o el vehículo ya está reservado ese día.
        """
        matricula = matricula.upper()
        datetime.strptime(fecha, "%Y-%m-%d")  # lanza ValueError si es inválida

        if self.__buscar(matricula) is None:
            raise ValueError(f"No existe ningún vehículo con la matrícula {matricula}.")
        if (matricula, fecha) in self.__reservas:
            raise ValueError(f"El vehículo {matricula} ya está reservado el {fecha}.")

        self.__reservas.append((matricula, fecha))
        guardar_reservas(self.__ruta_reservas, self.__reservas)

    def __buscar(self, matricula: str):
        """Busca un vehículo por matrícula.

        Args:
            matricula (str): Matrícula a buscar.

        Returns:
            Vehiculo | None: El vehículo encontrado, o None si no existe.
        """
        for vehiculo in self.__vehiculos:
            if vehiculo.matricula == matricula:
                return vehiculo
        return None
