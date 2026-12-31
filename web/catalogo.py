"""Preguntas que la web le hace a los proyectos de contenido/proyectos.py."""

from contenido.proyectos import PROYECTOS
from contenido.tecnologias import AREAS, POR_CLAVE, TECNOLOGIAS


def destacados():
    return [proyecto for proyecto in PROYECTOS if proyecto.destacado]


def buscar(slug):
    return next((proyecto for proyecto in PROYECTOS if proyecto.slug == slug), None)


def con_tecnologia(clave):
    return [proyecto for proyecto in PROYECTOS if clave in proyecto.tecnologias]


def tecnologias_usadas():
    """Las tecnologías de tus proyectos, sin repetir y en el orden en que aparecen."""
    claves = dict.fromkeys(clave for proyecto in PROYECTOS for clave in proyecto.tecnologias)
    return [POR_CLAVE[clave] for clave in claves]


def filtros():
    """Una tecnología que está en todos los proyectos no filtra nada, así que no sale."""
    return [t for t in tecnologias_usadas() if len(con_tecnologia(t.clave)) < len(PROYECTOS)]


def usos():
    """Cada tecnología usada, con los proyectos donde está."""
    resultado = []
    for tecnologia in tecnologias_usadas():
        proyectos = con_tecnologia(tecnologia.clave)
        resultado.append({
            'tecnologia': tecnologia,
            'proyectos': proyectos,
            'en_todos': len(proyectos) == len(PROYECTOS) > 1,
        })
    return resultado


def por_area():
    areas = [(nombre, [t for t in TECNOLOGIAS if t.area == clave]) for clave, nombre in AREAS.items()]
    return [(nombre, tecnologias) for nombre, tecnologias in areas if tecnologias]
