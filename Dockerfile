# Imagen base de Python
FROM python:3.13.16-slim

# Configuración del entorno
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Directorio de trabajo
WORKDIR /app

# Instalar dependencias
COPY requirements-docker.txt .
RUN pip install --no-cache-dir -r requirements-docker.txt

# Copiar los componentes de la API
COPY servicio/ ./servicio/

# Copiar los componentes del RAG
COPY src/servicio_rag.py \
     src/rag_indexer.py \
     src/logs_rag.py \
     src/metricas_consulta.py \
     src/registro_rag.py \
     src/registro_prompts.py \
     src/prevencion_prompt_inyeccion.py \
     src/indexar_projectpulse.py \
     ./src/

# Copiar prompts y corpus documental
COPY src/prompts/ ./src/prompts/
COPY src/corpus_projectpulse/ ./src/corpus_projectpulse/

# Copiar datos de compromisos
COPY datos/compromisos.json ./datos/

# Crear usuario sin privilegios
RUN useradd --create-home --uid 10001 app \
    && mkdir -p /app/src/vectorstore_projectpulse \
    && mkdir -p /app/logs \
    && chown -R app:app /app

USER app

# Puerto de la API
EXPOSE 8000

# Verificación automática de disponibilidad
HEALTHCHECK --interval=5s --timeout=3s --retries=3 \
  CMD python -c "import urllib.request as u; u.urlopen('http://127.0.0.1:8000/health')"

# Iniciar ProjectPulse
CMD ["uvicorn", "servicio.main:app", "--host", "0.0.0.0", "--port", "8000"]
