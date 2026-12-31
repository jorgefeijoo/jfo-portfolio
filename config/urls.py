from django.conf.urls.i18n import i18n_patterns
from django.urls import include, path

# El español va sin prefijo («/proyectos/») y el inglés con él («/en/projects/»).
urlpatterns = i18n_patterns(
    path('', include('web.urls')),
    prefix_default_language=False,
)

handler404 = 'web.views.no_encontrada'
