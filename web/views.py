from django.http import Http404
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods, require_safe

from contenido.proyectos import PROYECTOS
from contenido.tecnologias import POR_CLAVE, TECNOLOGIAS

from . import catalogo
from .forms import MensajeForm


@require_safe
def inicio(request):
    return render(request, 'web/inicio.html', {
        'proyectos': catalogo.destacados(),
        'tecnologias': TECNOLOGIAS,
        'formulario': MensajeForm(),
    })


@require_safe
def proyectos(request):
    """El listado. Con «?tecnologia=sql» enseña solo los que usan SQL."""
    filtros = catalogo.filtros()
    activa = POR_CLAVE.get(request.GET.get('tecnologia', ''))
    if activa not in filtros:
        activa = None
    return render(request, 'web/proyectos.html', {
        'proyectos': catalogo.con_tecnologia(activa.clave) if activa else PROYECTOS,
        'filtros': filtros,
        'activa': activa,
    })


@require_safe
def proyecto(request, slug):
    encontrado = catalogo.buscar(slug)
    if encontrado is None:
        raise Http404
    return render(request, 'web/proyecto.html', {'proyecto': encontrado})


@require_safe
def trayectoria(request):
    return render(request, 'web/trayectoria.html')


@require_safe
def tecnologias(request):
    return render(request, 'web/tecnologias.html', {
        'usos': catalogo.usos(),
        'areas': catalogo.por_area(),
    })


@require_http_methods(['GET', 'HEAD', 'POST'])
def contacto(request):
    formulario = MensajeForm(request.POST or None)
    if request.method == 'POST' and formulario.is_valid():
        # A un robot se le responde igual, pero su mensaje no se guarda.
        if not formulario.es_robot:
            formulario.save()
        return redirect('contacto_enviado')
    return render(request, 'web/contacto.html', {'formulario': formulario})


@require_safe
def contacto_enviado(request):
    return render(request, 'web/contacto_enviado.html')


def no_encontrada(request, exception):
    return render(request, 'web/no_encontrada.html', status=404)
