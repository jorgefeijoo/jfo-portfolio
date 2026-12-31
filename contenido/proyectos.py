"""Tus proyectos. Este es el único archivo que tienes que tocar para añadir uno.

PARA AÑADIR UN PROYECTO
  1. Crea la carpeta  contenido/imagenes/<slug>/  y mete dentro las capturas.
  2. Copia un bloque Proyecto(...) de abajo, pégalo donde quieras que salga
     y cambia los datos. El orden de esta lista es el orden de la web.
  3. Guarda. El listado, el contador, los filtros y su página salen solos.

Con destacado=True sale también en el inicio. Lo ideal son tres: los más importantes.

Si algo no cuadra (una imagen que no está, una tecnología mal escrita...),
Django te lo dice al arrancar. También puedes comprobarlo con:
    python manage.py check

LAS CAPTURAS
  tipo='web'    una captura horizontal, de 1600 px de ancho o más.
  tipo='movil'  una o dos capturas verticales, de 780 px de ancho o más.
                Súbelas sin marco: el borde del móvil lo dibuja la web.
"""

from .modelos import Proyecto, Texto

PROYECTOS = [
    Proyecto(
        slug='gestion-de-horarios',
        titulo=Texto('Gestión de horarios', 'Timetable manager'),
        descripcion=Texto(
            'Aplicación web para organizar los horarios del IES San Clemente. Proyecto en equipo.',
            'Web app to organise the timetables at IES San Clemente. Team project.',
        ),
        puntos=[
            Texto('Alumnado, profesorado, ciclos y módulos', 'Students, teachers, courses and modules'),
            Texto('Horario semanal con aulas y recreos', 'Weekly timetable with rooms and breaks'),
            Texto('Avisa si dos sesiones se solapan', 'Warns you if two sessions overlap'),
        ],
        tecnologias=['python', 'javascript', 'sql', 'docker', 'figma'],
        color='#0a2340',
        tipo='web',
        imagenes=['horario.webp'],
        destacado=True,
        enlace='https://github.com/a25jorgemc/horarios_sanclemente',
    ),
    Proyecto(
        slug='subscription-tracker',
        titulo=Texto('Subscription Tracker'),
        descripcion=Texto(
            'Aplicación web en PHP para controlar las suscripciones de cada mes.',
            'PHP web app to keep track of monthly subscriptions.',
        ),
        puntos=[
            Texto('Añadir, editar y borrar suscripciones', 'Add, edit and delete subscriptions'),
            Texto('Pagadas, pendientes y pausadas por separado', 'Paid, unpaid and paused in separate tabs'),
            Texto('Se arranca con un solo comando de Docker', 'Starts with a single Docker command'),
        ],
        tecnologias=['php', 'sql', 'docker'],
        color='#0b2f33',
        tipo='web',
        imagenes=['listado.webp'],
        destacado=True,
        enlace='https://github.com/jorgefeijoo/ProyectoPHP-DWCS-2026',
    ),
    Proyecto(
        slug='o-forno-do-peregrino',
        titulo=Texto('O forno do peregrino'),
        descripcion=Texto(
            'Web de un restaurante gallego inventado, con marca y diseño propios.',
            'Website for a made-up Galician restaurant, with its own brand and design.',
        ),
        puntos=[
            Texto('Logo, paleta y tipografía propios', 'Own logo, palette and typography'),
            Texto('Carta, vinos y formulario de reserva', 'Menu, wines and booking form'),
            Texto('Se adapta a móvil y ordenador', 'Works on mobile and desktop'),
        ],
        tecnologias=['html', 'css', 'javascript', 'figma'],
        color='#3a1a1b',
        tipo='web',
        imagenes=['inicio.webp'],
        destacado=True,
        enlace='https://ofornodoperegrino.nfy.fyi/index.html',
    ),
    Proyecto(
        slug='talleres-rivas',
        titulo=Texto('Talleres Rivas'),
        descripcion=Texto(
            'App móvil para pedir cita en el taller sin llamar.',
            'Mobile app to book a garage visit without calling.',
        ),
        puntos=[
            Texto('Cita con servicio, día y hora', 'Book by service, day and time'),
            Texto('Asistente para resolver dudas', 'Assistant to answer questions'),
            Texto('Historial y cancelación de citas', 'Booking history and cancellation'),
        ],
        tecnologias=['figma'],
        color='#33160a',
        tipo='movil',
        imagenes=['inicio.webp', 'fecha.webp'],
        enlace='https://www.figma.com/design/WkES2lquHmN7aW1lJiD3Dh',
    ),
    Proyecto(
        slug='xoga-dubra',
        titulo=Texto('Xoga Dubra'),
        descripcion=Texto(
            'Reserva de pistas para el polideportivo de Val do Dubra.',
            'Court booking for the Val do Dubra sports centre.',
        ),
        puntos=[
            Texto('Reserva en cuatro pasos', 'Booking in four steps'),
            Texto('Pádel, tenis, fútbol sala y frontón', 'Padel, tennis, futsal and fronton'),
            Texto('Avisos si una reserva cambia', 'Alerts if a booking changes'),
        ],
        tecnologias=['figma'],
        color='#10261a',
        tipo='movil',
        imagenes=['hora.webp', 'inicio.webp'],
        miniatura='inicio.webp',
        enlace='https://www.figma.com/design/eWkeMrej0E3xdtP8sVYixp',
    ),
]
