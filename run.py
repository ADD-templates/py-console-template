#!/usr/bin/env python3
# run.py
"""
Script de ejecución rápida.
Permite ejecutar la aplicación directamente con: python run.py
"""

import sys
from pathlib import Path

# Agregar src al path para imports
sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from src.main import main

if __name__ == "__main__":
    sys.exit(main())