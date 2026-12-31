from django.templatetags.static import static
from django.urls import translate_url
from django.utils.timezone import localdate
from django.utils.translation import gettext as _

from contenido.perfil import PERFIL


def pendiente(valor):
    """Los datos [entre corchetes] todavía no están rellenos."""
    return not valor or valor.startswith('[')


def _enlace(etiqueta, valor, prefijo=''):
    return {
        'etiqueta': etiqueta,
        'texto': valor.removeprefix('https://').removeprefix('www.').rstrip('/'),
        'url': '' if pendiente(valor) else prefijo + valor,
    }


def sitio(request):
    """Lo que necesitan todas las páginas: tus datos y el cambio de idioma."""
    direccion = request.get_full_path()
    sin_curriculum = pendiente(PERFIL.curriculum)
    curriculum = {
        'etiqueta': _('Currículum'),
        'texto': _('[Enlace a tu PDF]') if sin_curriculum else _('Descargar PDF'),
        'url': '' if sin_curriculum else static(f'documentos/{PERFIL.curriculum}'),
    }
    return {
        'perfil': PERFIL,
        'enlaces': [
            _enlace(_('Correo'), PERFIL.correo, 'mailto:'),
            _enlace('GitHub', PERFIL.github),
            _enlace('LinkedIn', PERFIL.linkedin),
            curriculum,
        ],
        'redes': [
            ('GitHub', 'github', 'https://github.com/' if pendiente(PERFIL.github) else PERFIL.github),
            ('LinkedIn', 'linkedin', 'https://www.linkedin.com/' if pendiente(PERFIL.linkedin) else PERFIL.linkedin),
        ],
        'seccion': request.resolver_match.url_name if request.resolver_match else '',
        'url_es': translate_url(direccion, 'es'),
        'url_en': translate_url(direccion, 'en'),
        'anio': localdate().year,
    }
