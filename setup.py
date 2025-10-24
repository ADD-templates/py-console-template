# setup.py
"""
Script de configuración para instalar el paquete.
Permite instalar la aplicación como un paquete Python.
"""

from setuptools import setup, find_packages
from pathlib import Path

# Leer el contenido del README
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding='utf-8')

setup(
    # Información básica del paquete
    name="mi_proyecto_python",
    version="0.1.0",
    author="Tu Nombre",
    author_email="tu_email@ejemplo.com",
    description="Una aplicación de consola en Python",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/tu_usuario/mi_proyecto_python",
    
    # Configuración de paquetes
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    
    # Versión de Python requerida
    python_requires=">=3.8",
    
    # Dependencias
    install_requires=[
        "python-dotenv>=1.0.0",
        # Agregar otras dependencias aquí
    ],
    
    # Dependencias extras
    extras_require={
        "dev": [
            "pytest>=7.4.3",
            "pytest-cov>=4.1.0",
            "flake8>=6.1.0",
            "black>=23.12.0",
        ],
    },
    
    # Clasificadores para PyPI
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    
    # Scripts de consola (punto de entrada)
    entry_points={
        "console_scripts": [
            "mi-proyecto=main:main",
        ],
    },
)