"""Las piezas con las que se escribe el contenido. No hace falta tocar este archivo."""

from dataclasses import dataclass, field

from django.utils.translation import get_language


class Texto:
    """Un texto en español y en inglés: al mostrarlo sale el del idioma activo.

    Si no pones la traducción, se usa el español en los dos idiomas.
    """

    def __init__(self, es, en=''):
        self.es = es
        self.en = en or es

    def __str__(self):
        return self.en if (get_language() or '').startswith('en') else self.es

    def __repr__(self):
        return f'Texto({self.es!r})'


@dataclass(frozen=True, kw_only=True)
class Tecnologia:
    clave: str    # la que se escribe en los proyectos: 'python'
    nombre: str   # la que se ve en la web: 'Python'
    area: str     # una de las claves de AREAS

    @property
    def logo(self):
        return f'logos/{self.clave}.svg'


@dataclass(frozen=True, kw_only=True)
class Proyecto:
    slug: str                  # va en la dirección: /proyectos/mi-proyecto/
    titulo: Texto
    descripcion: Texto
    puntos: list               # la lista con viñetas del detalle
    tecnologias: list          # claves de tecnologias.py, por orden
    color: str                 # color de fondo, oscuro: '#0a2340'
    tipo: str                  # 'web' (captura horizontal) o 'movil' (vertical)
    imagenes: list             # archivos de contenido/imagenes/<slug>/
    enlace: str                # a dónde lleva «Abrir proyecto»
    miniatura: str = ''        # imagen del listado; si no la pones, la primera
    destacado: bool = False    # True: sale también en el inicio

    @property
    def rutas(self):
        return [f'proyectos/{self.slug}/{nombre}' for nombre in self.imagenes]

    @property
    def ruta_miniatura(self):
        return f'proyectos/{self.slug}/{self.miniatura or self.imagenes[0]}'

    @property
    def fichas(self):
        """Las tecnologías del proyecto, con su nombre y su logo."""
        from .tecnologias import POR_CLAVE
        return [POR_CLAVE[clave] for clave in self.tecnologias]


@dataclass(frozen=True, kw_only=True)
class Etapa:
    momento: Texto
    titulo: Texto
    detalle: Texto             # en la página Trayectoria
    resumen: Texto = None      # en el inicio; si no lo pones, sale el detalle
    actual: bool = False       # la etapa en la que estás, en azul

    @property
    def corto(self):
        return self.resumen or self.detalle


@dataclass(frozen=True, kw_only=True)
class Modulo:
    nombre: Texto
    detalle: Texto


@dataclass(frozen=True, kw_only=True)
class Certificado:
    nombre: Texto
    centro: Texto


@dataclass(frozen=True, kw_only=True)
class Perfil:
    nombre: str
    nombre_completo: str
    frase: Texto
    correo: str
    github: str
    linkedin: str
    curriculum: str
    etapas: list = field(default_factory=list)
    modulos: list = field(default_factory=list)
    certificados: list = field(default_factory=list)
