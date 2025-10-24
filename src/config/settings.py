# src/config/settings.py
"""
Archivo de configuración principal.
Define constantes, configuraciones y variables de entorno.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Cargar variables de entorno desde .env
load_dotenv()

# Directorio raíz del proyecto
BASE_DIR = Path(__file__).resolve().parent.parent.parent


class Config:
    """
    Clase de configuración principal.
    Todas las configuraciones de la aplicación se definen aquí.
    """
    
    # Información de la aplicación
    APP_NAME = "Mi Proyecto Python"
    VERSION = "0.1.0"
    
    # Entorno de ejecución
    ENVIRONMENT = os.getenv("ENVIRONMENT", "development")
    DEBUG = os.getenv("DEBUG", "True").lower() == "true"
    
    # Rutas de directorios
    BASE_DIR = BASE_DIR
    LOG_DIR = BASE_DIR / "logs"
    DATA_DIR = BASE_DIR / "data"
    
    # Configuración de logging
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE = LOG_DIR / "app.log"
    
    # Configuraciones adicionales
    # DATABASE_URL = os.getenv("DATABASE_URL")
    # API_KEY = os.getenv("API_KEY")
    
    @classmethod
    def create_directories(cls):
        """Crea los directorios necesarios si no existen."""
        cls.LOG_DIR.mkdir(exist_ok=True)
        cls.DATA_DIR.mkdir(exist_ok=True)


# Crear directorios al importar
Config.create_directories()