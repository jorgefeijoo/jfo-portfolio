# Portfolio de Jorge Feijoo

Mi web personal: quién soy, qué estudio y los proyectos que he hecho. La diseñé en Figma y la
programé con Django. Está en español y en inglés.

![Página de inicio del portfolio](docs/inicio.webp)

## Qué tiene

- **Proyectos** con filtros por tecnología y una página de detalle para cada uno.
- **Dos idiomas:** español en `/` e inglés en `/en/`.
- **Formulario de contacto** que valida los datos y guarda los mensajes en la base de datos.
- **Diseño adaptable** a móvil y ordenador, con CSS propio y sin frameworks.

## Tecnologías

| Parte | Con qué está hecha |
|---|---|
| Backend | Python y Django 5.2 |
| Base de datos | MySQL 8.4 con Docker, o SQLite sin él |
| Frontend | Plantillas de Django, CSS y JavaScript |
| Entorno | Docker Compose |
| Diseño | Figma |

## Probarlo en tu ordenador

Todavía no está desplegado, pero se arranca con unos pocos comandos.

### Con Docker

```bash
git clone https://github.com/jorgefeijoo/jfo-portfolio.git
cd jfo-portfolio
docker compose up
```

Abre <http://localhost:8000>. La primera vez tarda un poco, porque descarga MySQL y construye la imagen.

### Sin Docker

Necesitas Python 3.10 o superior. Usa SQLite, así que no hay que instalar ninguna base de datos.

```bash
git clone https://github.com/jorgefeijoo/jfo-portfolio.git
cd jfo-portfolio
python3 -m venv .venv
source .venv/bin/activate       # en Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env            # en Windows: copy .env.example .env
python manage.py migrate
python manage.py runserver
```

### Tests

Con la instalación sin Docker:

```bash
python manage.py test
```

## Cómo está organizado

| Carpeta | Qué contiene |
|---|---|
| `contenido/` | Los datos: proyectos, estudios, tecnologías e imágenes |
| `web/` | La aplicación: vistas, plantillas, formulario, estilos y tests |
| `config/` | La configuración de Django |
| `locale/` | La traducción al inglés |

Dos decisiones de diseño:

- **Los proyectos están en el código, no en la base de datos.** Cambian poco y así quedan en el
  historial de Git. La base de datos solo guarda los mensajes del formulario.
- **El contenido se revisa al arrancar.** Si falta una imagen o hay una tecnología mal escrita,
  Django indica qué proyecto falla y por qué.

## Contacto

[GitHub](https://github.com/jorgefeijoo) · [jfoitav@gmail.com](mailto:jfoitav@gmail.com)
