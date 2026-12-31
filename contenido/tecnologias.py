"""Las tecnologías que salen en la web.

Para añadir una: guarda su logo en contenido/logos/<clave>.svg y añade su línea aquí.
"""

from .modelos import Tecnologia, Texto

AREAS = {
    'backend': Texto('Backend'),
    'datos': Texto('Bases de datos', 'Databases'),
    'frontend': Texto('Frontend'),
    'sistemas': Texto('Sistemas', 'Systems'),
    'diseno': Texto('Diseño', 'Design'),
}

TECNOLOGIAS = [
    Tecnologia(clave='java', nombre='Java', area='backend'),
    Tecnologia(clave='php', nombre='PHP', area='backend'),
    Tecnologia(clave='python', nombre='Python', area='backend'),
    Tecnologia(clave='django', nombre='Django', area='backend'),
    Tecnologia(clave='laravel', nombre='Laravel', area='backend'),
    Tecnologia(clave='sql', nombre='SQL', area='datos'),
    Tecnologia(clave='mongodb', nombre='MongoDB', area='datos'),
    Tecnologia(clave='git', nombre='Git', area='sistemas'),
    Tecnologia(clave='html', nombre='HTML', area='frontend'),
    Tecnologia(clave='css', nombre='CSS', area='frontend'),
    Tecnologia(clave='javascript', nombre='JavaScript', area='frontend'),
    Tecnologia(clave='vue', nombre='Vue.js', area='frontend'),
    Tecnologia(clave='figma', nombre='Figma', area='diseno'),
    Tecnologia(clave='linux', nombre='Linux', area='sistemas'),
    Tecnologia(clave='docker', nombre='Docker', area='sistemas'),
    Tecnologia(clave='kubernetes', nombre='Kubernetes', area='sistemas'),
]

POR_CLAVE = {tecnologia.clave: tecnologia for tecnologia in TECNOLOGIAS}
