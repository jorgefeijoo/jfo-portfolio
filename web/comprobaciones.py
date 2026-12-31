"""Revisa el contenido al arrancar y avisa si a un proyecto le falta algo."""

import re

from django.conf import settings
from django.core.checks import Error, Warning, register

from contenido.perfil import PERFIL
from contenido.proyectos import PROYECTOS
from contenido.tecnologias import AREAS, POR_CLAVE, TECNOLOGIAS

CONTENIDO = settings.BASE_DIR / 'contenido'


def _luminosidad(color):
    canales = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in canales]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


@register()
def comprobar_proyectos(app_configs, **kwargs):
    avisos = []
    vistos = set()
    for proyecto in PROYECTOS:
        def error(texto, pista=''):
            avisos.append(Error(f'Proyecto «{proyecto.slug}»: {texto}', hint=pista or None, id='contenido.E001'))

        if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', proyecto.slug):
            error('el slug solo puede tener minúsculas sin tilde, números y guiones.', "Por ejemplo: 'mi-proyecto'")
        if proyecto.slug in vistos:
            error('hay otro proyecto con el mismo slug.')
        vistos.add(proyecto.slug)

        for clave in proyecto.tecnologias:
            if clave not in POR_CLAVE:
                error(f'la tecnología «{clave}» no existe.', 'Están en contenido/tecnologias.py: ' + ', '.join(POR_CLAVE))

        if proyecto.tipo not in ('web', 'movil'):
            error(f"el tipo «{proyecto.tipo}» no existe.", "Usa 'web' o 'movil'.")

        if not proyecto.imagenes:
            error('necesita al menos una imagen.')
        for nombre in [*proyecto.imagenes, *filter(None, [proyecto.miniatura])]:
            if not (CONTENIDO / 'imagenes' / proyecto.slug / nombre).is_file():
                error(f'no encuentro la imagen «{nombre}».', f'Tiene que estar en contenido/imagenes/{proyecto.slug}/')

        if not re.fullmatch(r'#[0-9a-fA-F]{6}', proyecto.color):
            error(f'el color «{proyecto.color}» no vale.', "Escríbelo con seis cifras: '#0a2340'")
        elif 0.97 / (_luminosidad(proyecto.color) + 0.05) < 4.5:
            avisos.append(Warning(
                f'Proyecto «{proyecto.slug}»: el color {proyecto.color} es muy claro y el texto blanco no se leerá bien.',
                hint='Elige uno más oscuro.', id='contenido.W001',
            ))
    return avisos


@register()
def comprobar_tecnologias(app_configs, **kwargs):
    avisos = []
    for tecnologia in TECNOLOGIAS:
        if tecnologia.area not in AREAS:
            avisos.append(Error(f'Tecnología «{tecnologia.clave}»: el área «{tecnologia.area}» no existe.', id='contenido.E002'))
        if not (CONTENIDO / 'logos' / f'{tecnologia.clave}.svg').is_file():
            avisos.append(Error(f'Tecnología «{tecnologia.clave}»: falta contenido/logos/{tecnologia.clave}.svg', id='contenido.E003'))
    return avisos


@register()
def comprobar_perfil(app_configs, **kwargs):
    datos = {
        'correo': PERFIL.correo,
        'GitHub': PERFIL.github,
        'LinkedIn': PERFIL.linkedin,
        'currículum': PERFIL.curriculum,
        'formación anterior': ' '.join(etapa.titulo.es for etapa in PERFIL.etapas),
        'cursos y certificados': ' '.join(c.nombre.es for c in PERFIL.certificados),
    }
    faltan = [nombre for nombre, valor in datos.items() if '[' in valor]
    if not faltan:
        return []
    return [Warning('Te falta por rellenar: ' + ', '.join(faltan) + '.', hint='Está en contenido/perfil.py', id='contenido.W002')]
