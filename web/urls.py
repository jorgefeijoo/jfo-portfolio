from django.urls import path
from django.utils.translation import gettext_lazy as _

from . import views

# Las direcciones también se traducen: /proyectos/ y /en/projects/.
urlpatterns = [
    path('', views.inicio, name='inicio'),
    path(_('proyectos/'), views.proyectos, name='proyectos'),
    path(_('proyectos/<slug:slug>/'), views.proyecto, name='proyecto'),
    path(_('trayectoria/'), views.trayectoria, name='trayectoria'),
    path(_('tecnologias/'), views.tecnologias, name='tecnologias'),
    path(_('contacto/'), views.contacto, name='contacto'),
    path(_('contacto/enviado/'), views.contacto_enviado, name='contacto_enviado'),
]
