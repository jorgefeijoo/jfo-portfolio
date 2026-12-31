from django import forms
from django.utils.translation import gettext_lazy as _

from .models import Mensaje


class MensajeForm(forms.ModelForm):
    # Trampa para robots: está oculta, así que una persona nunca la rellena.
    web = forms.CharField(required=False, widget=forms.TextInput(attrs={'tabindex': '-1', 'autocomplete': 'off'}))

    class Meta:
        model = Mensaje
        fields = ['nombre', 'correo', 'mensaje']
        labels = {
            'nombre': _('Nombre'),
            'correo': _('Correo'),
            'mensaje': _('Mensaje'),
        }
        widgets = {
            'nombre': forms.TextInput(attrs={'placeholder': _('Tu nombre'), 'autocomplete': 'name'}),
            'correo': forms.EmailInput(attrs={'placeholder': _('nombre@ejemplo.com'), 'autocomplete': 'email'}),
            'mensaje': forms.Textarea(attrs={'placeholder': _('Cuéntame en qué puedo ayudarte'), 'rows': 4}),
        }
        error_messages = {
            'nombre': {'required': _('Escribe tu nombre.')},
            'correo': {
                'required': _('Escribe tu correo para que pueda responderte.'),
                'invalid': _('Este correo no parece válido. Revisa que tenga @ y dominio.'),
            },
            'mensaje': {'required': _('Escribe tu mensaje.')},
        }

    @property
    def es_robot(self):
        return bool(self.cleaned_data.get('web'))
