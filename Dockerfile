FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app

# Lo que necesita el conector de MySQL para instalarse, y gettext para las traducciones.
RUN apt-get update \
    && apt-get install -y --no-install-recommends build-essential default-libmysqlclient-dev gettext pkg-config \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt requirements-mysql.txt ./
RUN pip install --no-cache-dir -r requirements-mysql.txt

COPY . .
# La clave solo sirve para construir la imagen: al arrancar se usa la del servidor.
RUN export SECRET_KEY=construir \
    && python manage.py compilemessages -v 0 \
    && python manage.py collectstatic --noinput -v 0

RUN useradd --no-create-home web
USER web

EXPOSE 8000
CMD ["gunicorn", "config.wsgi", "--bind", "0.0.0.0:8000", "--workers", "2"]
