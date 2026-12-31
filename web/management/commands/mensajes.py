from django.core.management.base import BaseCommand
from django.utils.timezone import localtime

from web.models import Mensaje


class Command(BaseCommand):
    help = 'Enseña los mensajes que te han llegado por el formulario de contacto.'

    def handle(self, *args, **options):
        mensajes = Mensaje.objects.all()
        if not mensajes:
            self.stdout.write('Todavía no hay mensajes.')
        for mensaje in mensajes:
            self.stdout.write(self.style.SUCCESS(f'{localtime(mensaje.creado):%d/%m/%Y %H:%M}  {mensaje}'))
            self.stdout.write(f'{mensaje.mensaje}\n')
