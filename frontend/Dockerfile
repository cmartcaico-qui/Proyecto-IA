# Imagen base del servidor web
FROM nginx:alpine

# Configuración del servidor y conexión con FastAPI
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Copiar la interfaz de ProjectPulse
COPY index.html /usr/share/nginx/html/index.html

# Copiar la lógica del frontend
COPY app.js /usr/share/nginx/html/app.js

# Puerto interno del servidor web
EXPOSE 80