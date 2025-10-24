# src/utils/helpers.py
"""
Funciones de utilidad generales.
Helpers que pueden ser usados en diferentes partes de la aplicación.
"""

import logging
import sys
from pathlib import Path
from config.settings import Config


def setup_logging():
    """
    Configura el sistema de logging de la aplicación.
    Crea logs tanto en archivo como en consola.
    """
    # Crear directorio de logs si no existe
    Config.LOG_DIR.mkdir(exist_ok=True)
    
    # Configurar formato de logs
    log_format = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    date_format = "%Y-%m-%d %H:%M:%S"
    
    # Configurar logging
    logging.basicConfig(
        level=getattr(logging, Config.LOG_LEVEL),
        format=log_format,
        datefmt=date_format,
        handlers=[
            # Handler para archivo
            logging.FileHandler(Config.LOG_FILE, encoding='utf-8'),
            # Handler para consola
            logging.StreamHandler(sys.stdout)
        ]
    )


def clear_screen():
    """Limpia la pantalla de la consola."""
    import os
    os.system('cls' if os.name == 'nt' else 'clear')


def validate_input(prompt: str, input_type: type = str, validator=None):
    """
    Valida la entrada del usuario.
    
    Args:
        prompt: Mensaje a mostrar al usuario
        input_type: Tipo de dato esperado (str, int, float, etc.)
        validator: Función adicional de validación
    
    Returns:
        Valor validado del tipo especificado
    """
    while True:
        try:
            value = input_type(input(prompt))
            if validator and not validator(value):
                print("Entrada no válida. Intente nuevamente.")
                continue
            return value
        except ValueError:
            print(f"Por favor ingrese un valor de tipo {input_type.__name__}")
        except KeyboardInterrupt:
            print("\nOperación cancelada por el usuario.")
            sys.exit(0)