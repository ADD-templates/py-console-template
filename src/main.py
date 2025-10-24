# src/main.py
"""
Punto de entrada principal de la aplicación de consola.
Aquí se maneja la lógica principal y el flujo del programa.
"""

import sys
import logging
from config.settings import Config
from utils.helpers import setup_logging


def main():
    """
    Función principal de la aplicación.
    Aquí inicia la ejecución del programa.
    """
    # Configurar logging
    setup_logging()
    logger = logging.getLogger(__name__)
    
    logger.info("Iniciando aplicación...")
    
    try:
        # TODO: Implementar la lógica principal aquí
        print("¡Hola! Esta es tu aplicación de consola.")
        print(f"Versión: {Config.VERSION}")
        
        # Ejemplo de uso
        # from modules.example_module import ExampleClass
        # ejemplo = ExampleClass()
        # ejemplo.run()
        
        logger.info("Aplicación ejecutada correctamente")
        return 0
        
    except Exception as e:
        logger.error(f"Error en la aplicación: {e}", exc_info=True)
        return 1


if __name__ == "__main__":
    sys.exit(main())