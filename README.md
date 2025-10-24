# Mi Proyecto Python

Aplicación de consola desarrollada en Python 3.12+

## 📋 Descripción

Este es un proyecto base para aplicaciones de consola en Python, con una estructura profesional y escalable.

## 🚀 Características

- ✅ Estructura de proyecto profesional
- ✅ Configuración con variables de entorno
- ✅ Sistema de logging
- ✅ Tests con pytest
- ✅ Soporte para Docker
- ✅ Linting y formateo de código

## 📁 Estructura del Proyecto
```
mi_proyecto/
├── src/                # Código fuente
│   ├── config/        # Configuraciones
│   ├── modules/       # Módulos de la aplicación
│   └── utils/         # Utilidades
├── tests/             # Tests
├── logs/              # Archivos de log
├── data/              # Datos
└── docs/              # Documentación
```

## 🛠️ Instalación

### Requisitos Previos

- Python 3.8 o superior
- pip
- virtualenv (opcional pero recomendado)

### Instalación Local

1. **Clonar el repositorio**
```bash
   git clone https://github.com/tu_usuario/mi_proyecto_python.git
   cd mi_proyecto_python
```

2. **Crear ambiente virtual**
```bash
   python -m venv venv
```

3. **Activar el ambiente virtual**
   - En Windows:
```bash
     venv\Scripts\activate
```
   - En Linux/Mac:
```bash
     source venv/bin/activate
```

4. **Instalar dependencias**
```bash
   pip install --upgrade pip
   pip install -r requirements.txt
```

5. **Configurar variables de entorno**
```bash
   cp .env.example .env
   # Edita el archivo .env con tus configuraciones
```

## ▶️ Uso

### Ejecución Local
```bash
# Opción 1: Usando el script run.py
python run.py

# Opción 2: Ejecutando el módulo directamente
python -m src.main

# Opción 3: Si instalaste el paquete
mi-proyecto
```

### Ejecución con Docker

1. **Construir la imagen**
```bash
   docker build -t mi-proyecto-python .
```

2. **Ejecutar el contenedor**
```bash
   docker run --rm mi-proyecto-python
```

3. **Usar Docker Compose**
```bash
   docker-compose up
```

## 🧪 Tests
```bash
# Ejecutar todos los tests
pytest

# Ejecutar con cobertura
pytest --cov=src

# Ejecutar tests específicos
pytest tests/test_main.py
```

## 🎨 Linting y Formateo
```bash
# Formatear código con black
black src/

# Ordenar imports con isort
isort src/

# Verificar código con flake8
flake8 src/

# Análisis estático con pylint
pylint src/
```

## 📦 Dependencias

Las principales dependencias del proyecto son:

- `python-dotenv`: Manejo de variables de entorno
- Agrega aquí las librerías que uses

Para ver todas las dependencias, consulta `requirements.txt`.

## 🔧 Configuración

El proyecto utiliza variables de entorno para su configuración. Copia el archivo `.env.example` a `.env` y ajusta los valores según tus necesidades:
```bash
ENVIRONMENT=development
DEBUG=True
LOG_LEVEL=INFO
```

## 📝 Desarrollo

### Agregar nuevas dependencias
```bash
# Instalar y agregar a requirements.txt
pip install nombre-paquete
pip freeze > requirements.txt
```

### Crear un nuevo módulo

1. Crea un archivo en `src/modules/`
2. Importa el módulo en `src/modules/__init__.py`
3. Úsalo desde `src/main.py`

## 🐳 Docker

### Variables de entorno en Docker

Puedes pasar variables de entorno al contenedor de varias formas:
```bash
# Usando -e
docker run -e DEBUG=True mi-proyecto-python

# Usando --env-file
docker run --env-file .env mi-proyecto-python
```

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## 👤 Autor

**Tu Nombre**
- Email: tu_email@ejemplo.com
- GitHub: [@tu_usuario](https://github.com/tu_usuario)

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📞 Soporte

Si tienes alguna pregunta o problema, por favor abre un issue en GitHub.

---

⭐️ Si este proyecto te fue útil, considera darle una estrella en GitHub!