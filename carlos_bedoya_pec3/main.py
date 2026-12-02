"""Punto de entrada del Sistema de Gestión de Flota y Reservas."""

import logging
import os

from app.gestor import GestorSistema

CARPETA = os.path.dirname(os.path.abspath(__file__))

logging.basicConfig(
    filename=os.path.join(CARPETA, "errores.log"),
    level=logging.WARNING,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8",
)


def mostrar_menu() -> None:
    """Muestra las opciones disponibles del menú principal."""
    print("\n=== FLOTA Y RESERVAS ===")
    print("1. Ver flota")
    print("2. Añadir vehículo")
    print("3. Reservar vehículo")
    print("4. Ver reservas")
    print("5. Salir")


def main() -> None:
    """Ejecuta el bucle principal del programa."""
    gestor = GestorSistema(
        os.path.join(CARPETA, "vehiculos.txt"),
        os.path.join(CARPETA, "reservas.txt"),
    )

    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ")

        try:
            if opcion == "1":
                if not gestor.vehiculos:
                    print("No hay vehículos en la flota.")
                for vehiculo in gestor.vehiculos:
                    print(vehiculo)

            elif opcion == "2":
                tipo = input("Tipo (coche/moto): ")
                matricula = input("Matrícula: ")
                modelo = input("Modelo: ")
                gestor.añadir_vehiculo(tipo, matricula, modelo)
                print("Vehículo añadido correctamente.")

            elif opcion == "3":
                matricula = input("Matrícula: ")
                fecha = input("Fecha (AAAA-MM-DD): ")
                gestor.reservar_vehiculo(matricula, fecha)
                print("Reserva realizada correctamente.")

            elif opcion == "4":
                if not gestor.reservas:
                    print("No hay reservas.")
                for matricula, fecha in gestor.reservas:
                    print(f"{matricula} - {fecha}")

            elif opcion == "5":
                print("¡Hasta luego!")
                break

            else:
                print("Opción no válida, intenta de nuevo.")

        except ValueError as error:
            logging.warning("Dato no válido: %s", error)
            print(f"Error: {error}")
        except Exception as error:
            logging.error("Error inesperado: %s", error)
            print("Ocurrió un error inesperado. Revisa errores.log")


if __name__ == "__main__":
    main()
