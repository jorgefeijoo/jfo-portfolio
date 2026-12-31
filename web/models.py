from django.db import models


class Mensaje(models.Model):
    """Un mensaje enviado desde el formulario de contacto."""

    nombre = models.CharField(max_length=100)
    correo = models.EmailField()
    mensaje = models.TextField(max_length=3000)
    creado = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-creado']

    def __str__(self):
        return f'{self.nombre} <{self.correo}>'
