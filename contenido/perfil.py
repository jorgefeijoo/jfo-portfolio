"""Tus datos. Lo que está [entre corchetes] falta por rellenar."""

from .modelos import Certificado, Etapa, Modulo, Perfil, Texto

PERFIL = Perfil(
    nombre='Jorge Feijoo',
    nombre_completo='Jorge Feijoo Oitaven',
    frase=Texto('Desarrollador web.', 'Web developer.'),

    # Escríbelos sin corchetes. Las direcciones, completas: 'https://github.com/tu-usuario'
    correo='jfoitav@gmail.com',
    github='https://github.com/jorgefeijoo',
    linkedin='[linkedin.com/in/tu-usuario]',
    curriculum='Jorge-Feijoo-Oitaven-CV.pdf',  # está en contenido/documentos/

    etapas=[
        Etapa(
            momento=Texto('Antes', 'Before'),
            titulo=Texto('Bachillerato', 'Bachillerato (upper secondary)'),
            detalle=Texto(
                'IES Xelmírez I, Santiago de Compostela. De 2023 a 2025.',
                'IES Xelmírez I, Santiago de Compostela (Spain). 2023 to 2025.',
            ),
        ),
        Etapa(
            momento=Texto('Ahora', 'Now'),
            titulo=Texto('Desarrollo de Aplicaciones Web', 'Web Application Development'),
            detalle=Texto(
                'IES San Clemente, Galicia. 2.º curso del ciclo superior.',
                'IES San Clemente, Galicia (Spain). Second year, higher vocational training.',
            ),
            actual=True,
        ),
    ],

    modulos=[
        Modulo(
            nombre=Texto('Desarrollo web en entorno servidor', 'Server-side web development'),
            detalle=Texto('La lógica y los datos que hay detrás de una web.', 'The logic and data behind a website.'),
        ),
        Modulo(
            nombre=Texto('Desarrollo web en entorno cliente', 'Client-side web development'),
            detalle=Texto('Lo que ocurre en el navegador, con JavaScript.', 'What happens in the browser, with JavaScript.'),
        ),
        Modulo(
            nombre=Texto('Diseño de interfaces web', 'Web interface design'),
            detalle=Texto('Usabilidad, prototipos y diseño en Figma.', 'Usability, prototypes and design in Figma.'),
        ),
        Modulo(
            nombre=Texto('Despliegue de aplicaciones web', 'Web application deployment'),
            detalle=Texto('Servidores y puesta en marcha de proyectos.', 'Servers and getting projects live.'),
        ),
    ],

    certificados=[
        Certificado(
            nombre=Texto('Inglés, nivel B1/B2', 'English, level B1/B2'),
            centro=Texto('Escuela Oficial de Idiomas', 'Escuela Oficial de Idiomas (official language school)'),
        ),
    ],
)
