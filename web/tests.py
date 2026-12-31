from django.contrib.staticfiles import finders
from django.test import TestCase
from django.urls import reverse
from django.utils.translation import override

from contenido.modelos import Proyecto, Texto
from contenido.perfil import PERFIL
from contenido.proyectos import PROYECTOS

from .comprobaciones import comprobar_proyectos
from .models import Mensaje

DATOS = {'nombre': 'Ana', 'correo': 'ana@ejemplo.com', 'mensaje': 'Hola, Jorge.'}


def proyecto(**cambios):
    datos = {
        'slug': 'nuevo', 'titulo': Texto('Nuevo', 'New'), 'descripcion': Texto('Uno más'), 'puntos': [],
        'tecnologias': ['php'], 'color': '#101010', 'tipo': 'web', 'imagenes': ['no-existe.webp'],
        'enlace': 'https://ejemplo.com',
    }
    return Proyecto(**{**datos, **cambios})


class con_proyecto:
    """Añade un proyecto a la lista mientras dura el bloque «with»."""

    def __init__(self, nuevo):
        self.nuevo = nuevo

    def __enter__(self):
        PROYECTOS.append(self.nuevo)

    def __exit__(self, *error):
        PROYECTOS.remove(self.nuevo)


class PaginasTest(TestCase):
    def test_todas_las_paginas_cargan_en_los_dos_idiomas(self):
        nombres = ['inicio', 'proyectos', 'trayectoria', 'tecnologias', 'contacto', 'contacto_enviado']
        for idioma in ('es', 'en'):
            with override(idioma):
                urls = [reverse(nombre) for nombre in nombres]
                urls += [reverse('proyecto', args=[p.slug]) for p in PROYECTOS]
            for url in urls:
                with self.subTest(url=url):
                    respuesta = self.client.get(url)
                    self.assertEqual(respuesta.status_code, 200)
                    self.assertContains(respuesta, f'<html lang="{idioma}">')

    def test_el_cambio_de_idioma_lleva_a_la_misma_pagina(self):
        respuesta = self.client.get('/proyectos/?tecnologia=sql')
        self.assertContains(respuesta, 'href="/en/projects/?tecnologia=sql"')

    def test_un_proyecto_que_no_existe_da_404(self):
        self.assertEqual(self.client.get('/proyectos/no-existe/').status_code, 404)

    def test_no_hay_panel_de_administracion(self):
        self.assertEqual(self.client.get('/admin/').status_code, 404)

    def test_el_curriculum_se_puede_descargar(self):
        self.assertContains(self.client.get('/contacto/'), f'documentos/{PERFIL.curriculum}')
        self.assertIsNotNone(finders.find(f'documentos/{PERFIL.curriculum}'))


class ProyectosTest(TestCase):
    def test_el_inicio_solo_ensena_los_destacados(self):
        inicio = self.client.get('/')
        self.assertContains(inicio, '<a class="boton" href="/proyectos/">')
        for uno in PROYECTOS:
            veces = 1 if uno.destacado else 0
            self.assertContains(inicio, f'href="/proyectos/{uno.slug}/"', count=veces)

    def test_los_enlaces_de_github_llevan_al_perfil(self):
        inicio = self.client.get('/')
        self.assertContains(inicio, f'href="{PERFIL.github}"')
        self.assertNotContains(inicio, 'href="https://github.com/"')

    def test_al_anadir_un_proyecto_sale_en_la_web(self):
        with con_proyecto(proyecto()):
            listado = self.client.get('/proyectos/')
            self.assertContains(listado, f'{len(PROYECTOS)} proyectos')
            self.assertContains(listado, '/proyectos/nuevo/')
            self.assertContains(listado, '?tecnologia=php')
            self.assertEqual(self.client.get('/proyectos/nuevo/').status_code, 200)
            self.assertContains(self.client.get('/en/projects/nuevo/'), 'New')

    def test_el_filtro_ensena_solo_los_de_esa_tecnologia(self):
        respuesta = self.client.get('/proyectos/?tecnologia=python')
        esperados = [p for p in PROYECTOS if 'python' in p.tecnologias]
        self.assertEqual(respuesta.context['proyectos'], esperados)

    def test_un_filtro_inventado_ensena_todos(self):
        respuesta = self.client.get('/proyectos/?tecnologia=<script>')
        self.assertEqual(len(respuesta.context['proyectos']), len(PROYECTOS))
        self.assertNotContains(respuesta, '<script>"')


class ComprobacionesTest(TestCase):
    def test_los_proyectos_de_ahora_estan_bien(self):
        self.assertEqual(comprobar_proyectos(None), [])

    def test_avisa_de_lo_que_falla(self):
        malo = proyecto(slug='Con Espacios', tecnologias=['phyton'], color='rojo', tipo='tele')
        with con_proyecto(malo):
            avisos = ' '.join(aviso.msg for aviso in comprobar_proyectos(None))
        for texto in ('slug', 'phyton', 'rojo', 'tele', 'no-existe.webp'):
            self.assertIn(texto, avisos)

    def test_avisa_si_el_color_es_claro(self):
        with con_proyecto(proyecto(color='#ffee00')):
            self.assertIn('muy claro', ' '.join(aviso.msg for aviso in comprobar_proyectos(None)))


class ContactoTest(TestCase):
    def test_guarda_el_mensaje(self):
        respuesta = self.client.post('/contacto/', DATOS)
        self.assertRedirects(respuesta, '/contacto/enviado/')
        self.assertEqual(Mensaje.objects.get().correo, 'ana@ejemplo.com')

    def test_si_hay_errores_los_explica_y_no_guarda(self):
        respuesta = self.client.post('/contacto/', {**DATOS, 'correo': 'ana'})
        self.assertContains(respuesta, 'Este correo no parece válido')
        self.assertContains(respuesta, 'Hola, Jorge.')
        self.assertFalse(Mensaje.objects.exists())

    def test_el_mensaje_de_un_robot_no_se_guarda(self):
        self.client.post('/contacto/', {**DATOS, 'web': 'http://spam.com'})
        self.assertFalse(Mensaje.objects.exists())
