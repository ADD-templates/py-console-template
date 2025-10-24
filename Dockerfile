# Dockerfile
# Configuración para crear la imagen Docker de la aplicación

# Usar imagen base oficial de Python
FROM python:3.12-slim

# Establecer metadata de la imagen
LABEL maintainer="tu_email@ejemplo.com"
LABEL description="Aplicación de consola Python"

# Establecer el directorio de trabajo en el contenedor
WORKDIR /app

# Variables de entorno
# Evita que Python escriba archivos .pyc
ENV PYTHONDONTWRITEBYTECODE=1
# Evita el buffering de stdout/stderr
ENV PYTHONUNBUFFERED=1
# Establece el PATH para encontrar módulos
ENV PYTHONPATH=/app/src

# Instalar dependencias del sistema si son necesarias
# RUN apt-get update && apt-get install -y \
#     gcc \
#     && rm -rf /var/lib/apt/lists/*

# Copiar archivos de requirements primero (para cache de Docker)
COPY requirements.txt .

# Instalar dependencias de Python
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copiar el código fuente de la aplicación
COPY src/ ./src/
COPY run.py .

# Crear directorios necesarios
RUN mkdir -p logs data

# Crear usuario no-root para mayor seguridad
RUN useradd -m -u 1000 appuser && \
    chown -R appuser:appuser /app
USER appuser

# Comando por defecto al ejecutar el contenedor
CMD ["python", "run.py"]