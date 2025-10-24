mi_proyecto/
│
├── venv/                          # Ambiente virtual (se crea con: python -m venv venv)
│
├── src/                           # Código fuente de la aplicación
│   ├── __init__.py
│   ├── main.py                    # Punto de entrada principal
│   ├── config/                    # Configuraciones
│   │   ├── __init__.py
│   │   └── settings.py
│   ├── utils/                     # Utilidades y helpers
│   │   ├── __init__.py
│   │   └── helpers.py
│   └── modules/                   # Módulos de la aplicación
│       ├── __init__.py
│       └── example_module.py
│
├── tests/                         # Tests unitarios y de integración
│   ├── __init__.py
│   ├── test_main.py
│   └── test_example_module.py
│
├── docs/                          # Documentación adicional
│   └── usage.md
│
├── logs/                          # Carpeta para logs (se crea automáticamente)
│   └── .gitkeep
│
├── data/                          # Datos de entrada/salida
│   └── .gitkeep
│
├── .env.example                   # Ejemplo de variables de entorno
├── .env                           # Variables de entorno (NO subir a git)
├── .gitignore                     # Archivos a ignorar por Git
├── .dockerignore                  # Archivos a ignorar por Docker
├── Dockerfile                     # Configuración de Docker
├── docker-compose.yml             # Orquestación de contenedores
├── requirements.txt               # Dependencias del proyecto
├── requirements-dev.txt           # Dependencias de desarrollo
├── setup.py                       # Instalación del paquete
├── pytest.ini                     # Configuración de pytest
├── .flake8                        # Configuración de linter
├── README.md                      # Documentación principal
└── run.py                         # Script de ejecución rápida