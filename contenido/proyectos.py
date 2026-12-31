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
        tecnologias=['python', 'javascript', 'sql', 'figma'],
        color='#0a2340',
        tipo='web',
        imagenes=['horario.webp'],
        destacado=True,
        enlace='https://www.figma.com/design/HJikYE4K9Pjld3k5Q4XGOG',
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
        enlace='https://github.com/jorgefeijoo/ProyectoPHP-DWCS-2026',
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
        destacado=True,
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
    Proyecto(
        slug='bandua-wargames',
        titulo=Texto('Bandua Wargames'),
        descripcion=Texto(
            'El checkout de la tienda, del modelo de datos al pago.',
            'The shop checkout, from the data model to payment.',
        ),
        puntos=[
            Texto('Compra como invitado o con cuenta', 'Check out as a guest or with an account'),
            Texto('Tarjeta, PayPal y transferencia', 'Card, PayPal and bank transfer'),
            Texto('Códigos promocionales', 'Promo codes'),
        ],
        tecnologias=['sql', 'figma'],
        color='#2b2a1c',
        tipo='web',
        imagenes=['checkout.webp'],
        destacado=True,
        enlace='https://www.figma.com/design/cLWriXWJ82YODzscUXU7ux',
    ),
    Proyecto(
        slug='compila',
        titulo=Texto('Compila'),
        descripcion=Texto(
            'Gestión de una plataforma de cursos de programación.',
            'Management of a programming course platform.',
        ),
        puntos=[
            Texto('Cursos, módulos y evaluaciones', 'Courses, modules and assessments'),
            Texto('Alumnado y profesorado', 'Students and teachers'),
            Texto('Base de datos diseñada desde cero', 'Database designed from scratch'),
        ],
        tecnologias=['sql', 'figma'],
        color='#1d1738',
        tipo='web',
        imagenes=['cursos.webp'],
        enlace='https://www.figma.com/design/xtjbiDsi3RGyrnTzzdlq7u',
    ),
]
