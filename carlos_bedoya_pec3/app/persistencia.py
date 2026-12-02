"""Funciones para leer y escribir la flota y las reservas en archivos .txt.

Formato de vehiculos.txt:  Coche,1234ABC,Seat Leon
Formato de reservas.txt:   1234ABC,2024-12-01
"""

import logging

from app.vehiculos import Coche, Moto


def cargar_vehiculos(ruta: str) -> list:
    """Lee el archivo de la flota y crea un objeto por cada línea.

    Args:
        ruta (str): Ruta del archivo vehiculos.txt.

    Returns:
        list: Lista de objetos Coche o Moto. Vacía si hay un error.
    """
    vehiculos = []
    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                linea = linea.strip()
                if not linea:
                    continue
                tipo, matricula, modelo = linea.split(",")
                if tipo == "Coche":
                    vehiculos.append(Coche(matricula, modelo))
                elif tipo == "Moto":
                    vehiculos.append(Moto(matricula, modelo))
                else:
                    logging.error("Tipo desconocido en %s: %s", ruta, linea)
    except FileNotFoundError:
        logging.error("No existe el archivo %s, se empieza con la flota vacía", ruta)
    except ValueError:
        logging.error("Línea con formato incorrecto en %s", ruta)
    except OSError as error:
        logging.error("No se pudo leer %s: %s", ruta, error)
    return vehiculos


def guardar_vehiculos(ruta: str, vehiculos: list) -> None:
    """Escribe la flota completa en el archivo, una línea por vehículo.

    Args:
        ruta (str): Ruta del archivo vehiculos.txt.
        vehiculos (list): Lista de objetos Vehiculo a guardar.
    """
    try:
        with open(ruta, "w", encoding="utf-8") as archivo:
            for v in vehiculos:
                archivo.write(f"{v.tipo},{v.matricula},{v.modelo}\n")
    except OSError as error:
        logging.error("No se pudo guardar %s: %s", ruta, error)


def cargar_reservas(ruta: str) -> list:
    """Lee el archivo de reservas.

    Args:
        ruta (str): Ruta del archivo reservas.txt.

    Returns:
        list: Lista de tuplas (matricula, fecha). Vacía si hay un error.
    """
    reservas = []
    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                linea = linea.strip()
                if not linea:
                    continue
                matricula, fecha = linea.split(",")
                reservas.append((matricula, fecha))
    except FileNotFoundError:
        logging.error("No existe el archivo %s, se empieza sin reservas", ruta)
    except ValueError:
        logging.error("Línea con formato incorrecto en %s", ruta)
    except OSError as error:
        logging.error("No se pudo leer %s: %s", ruta, error)
    return reservas


def guardar_reservas(ruta: str, reservas: list) -> None:
    """Escribe todas las reservas en el archivo, una línea por reserva.

    Args:
        ruta (str): Ruta del archivo reservas.txt.
        reservas (list): Lista de tuplas (matricula, fecha) a guardar.
    """
    try:
        with open(ruta, "w", encoding="utf-8") as archivo:
            for matricula, fecha in reservas:
                archivo.write(f"{matricula},{fecha}\n")
    except OSError as error:
        logging.error("No se pudo guardar %s: %s", ruta, error)
