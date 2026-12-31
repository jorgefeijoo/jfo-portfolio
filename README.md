# Portfolio de Jorge Feijoo

Web hecha con Django a partir del diseño de Figma. Está en español (`/`) y en inglés (`/en/`).
Los proyectos se añaden desde el código: no hay panel de administración ni usuarios.

## Arrancarlo en tu ordenador

### Con Docker (usa MySQL)

```bash
docker compose up
```

Abre <http://localhost:8000>. La primera vez tarda, porque descarga MySQL y construye la imagen.

### Sin Docker (usa un archivo SQLite)

Necesitas Python 3.10 o superior.

```bash
python -m venv .venv
.venv\Scripts\activate          # en Linux o Mac: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env          # en Linux o Mac: cp .env.example .env
python manage.py migrate
python manage.py runserver
```

## Añadir un proyecto

1. Crea la carpeta `contenido/imagenes/mi-proyecto/` y mete dentro las capturas.
2. Abre `contenido/proyectos.py`, copia un bloque y cambia los datos:

```python
Proyecto(
    slug='mi-proyecto',                       # igual que la carpeta de imágenes
    titulo=Texto('Mi proyecto', 'My project'),  # español, inglés
    descripcion=Texto('Qué hace, en una frase.', 'What it does, in one sentence.'),
    puntos=[
        Texto('Primera cosa que hace', 'First thing it does'),
        Texto('Segunda cosa que hace', 'Second thing it does'),
    ],
    tecnologias=['php', 'laravel', 'sql'],    # claves de contenido/tecnologias.py
    color='#1b2430',                          # fondo oscuro
    tipo='web',                               # 'web' o 'movil'
    imagenes=['captura.png'],
    enlace='https://github.com/tu-usuario/mi-proyecto',
),
```

3. Guarda. Salen solos el listado, el contador, los filtros y su página de detalle.

El orden de la lista es el orden de la web. En el inicio solo salen los que tengan
`destacado=True`; lo ideal son tres.

| Tipo | Captura | Tamaño |
|---|---|---|
| `web` | Horizontal | 1600 px de ancho o más |
| `movil` | Una o dos, verticales y **sin marco** (lo dibuja la web) | 780 px de ancho o más |

Si te equivocas (falta una imagen, una tecnología mal escrita, un color demasiado claro...), Django te
dice qué proyecto y qué falla al arrancar. También con `python manage.py check`.

## Dónde está cada cosa

| Quiero cambiar... | Archivo |
|---|---|
| Los proyectos | `contenido/proyectos.py` |
| Mi correo, GitHub, LinkedIn, CV, estudios y cursos | `contenido/perfil.py` |
| Las tecnologías y sus logos | `contenido/tecnologias.py` y `contenido/logos/` |
| Los colores y las medidas | `web/static/web/css/estilos.css` |
| La foto de la portada | `web/static/web/img/portada.webp` |
| El HTML de cada página | `web/templates/web/` |
| Los textos fijos en inglés | `locale/en/LC_MESSAGES/django.po` |

Después de cambiar `django.po` hay que compilarlo. Con Docker:
`docker compose exec -u root web python manage.py compilemessages`

## Cómo funciona

- `web/urls.py` decide qué vista atiende cada dirección.
- `web/views.py` tiene una función por página: pide los datos y elige la plantilla.
- `web/catalogo.py` responde a preguntas sobre los proyectos: cuáles usan SQL, qué filtros hay...
- `web/comprobaciones.py` revisa el contenido al arrancar.
- La base de datos solo guarda los mensajes del formulario (`web/models.py`). Los proyectos no están
  ahí porque ya viven en el código: tenerlos en dos sitios sería duplicarlos.

## Leer los mensajes del formulario

```bash
python manage.py mensajes
docker compose exec web python manage.py mensajes    # con Docker
```

## Tests

```bash
python manage.py test
```

## Antes de publicarlo

- [ ] Rellena lo que está entre corchetes en `contenido/perfil.py`.
- [ ] Comparte los archivos de Figma como «cualquiera con el enlace puede ver».
- [ ] En el servidor, crea un `.env` con `DEBUG=False`, `SECRET_KEY`, `ALLOWED_HOSTS`,
      `CSRF_TRUSTED_ORIGINS` y los datos de MySQL. En `.env.example` está explicado cada uno.
- [ ] Ejecuta `python manage.py migrate` y `python manage.py check --deploy`.
- [ ] El formulario guarda nombres y correos, así que añade un aviso de privacidad.
