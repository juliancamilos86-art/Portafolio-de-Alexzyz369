"""
models/portfolio_data.py
-------------------------
Capa MODELO del proyecto (patrón MVC).

Aquí vive toda la información del portafolio como datos puros
(diccionarios / listas), separada por completo de la presentación
(templates) y del enrutamiento (app.py).

Ventaja de tenerlo así: si mañana quieres traer estos datos desde
una base de datos (PostgreSQL, SQLite, etc.) en lugar de tenerlos
"hardcodeados", solo tienes que cambiar ESTE archivo. Las vistas
(templates) y el controlador (app.py) no se enteran del cambio.
"""

PROFILE = {
    "name": "Piter",
    "handle": "piter@portfolio",
    "github_user": "alexzyz369",
    "github_url": "https://github.com/alexzyz369",
    "email": "piteralexanderlozano2007@gmail.com",
    "headline": "Piter — construyendo su camino en programación y ciberseguridad.",
    "lead": (
        "Aprendiz enfocado en convertirse en programador y conseguir un "
        "trabajo remoto mejor pagado. Actualmente practicando con Django "
        "y GitHub."
    ),
    "availability": "disponible para oportunidades remotas",
    "about_paragraphs": [
        "Soy <strong>Piter</strong>, aprendiz de programación y ciberseguridad. "
        "Estoy construyendo mi base con constancia: cada práctica en Python, "
        "cada commit en GitHub, es un paso hacia mi objetivo.",
        "Mi meta es clara: convertirme en <strong>programador</strong> y "
        "conseguir un <strong>trabajo remoto mejor pagado</strong>. Ahora "
        "mismo estoy practicando con <strong>Django</strong> y afianzando "
        "mi flujo de trabajo con <strong>GitHub</strong>.",
    ],
    "current_goal": (
        "Pasar de \"practicar con Django\" a construir proyectos reales y "
        "desplegables, aplicando buenas prácticas de seguridad desde el inicio."
    ),
    "year": 2026,
}

# Cada habilidad tiene un nivel de 1 a 3 (usado para pintar la barra de progreso)
SKILLS = [
    {"name": "Python", "icon": ".py", "level": 1, "label": "Aprendiendo"},
    {"name": "Ciberseguridad", "icon": "sec", "level": 1, "label": "Aprendiendo"},
    {"name": "Git / GitHub", "icon": "git", "level": 1, "label": "Aprendiendo"},
]

PROJECTS = [
    {
        "name": "Plataforma Django multi-tenant",
        "status": "En desarrollo",
        "status_class": "dev",
        "description": (
            "Aplicación Django con arquitectura multi-tenant, base de datos "
            "PostgreSQL alojada en Neon, manejo de variables de entorno para "
            "no exponer secretos, y despliegue en Render."
        ),
        "tags": ["Django", "PostgreSQL", "Neon", "Render", "Env vars"],
    },
    {
        "name": "Prácticas de Django + GitHub",
        "status": "Práctica",
        "status_class": "practice",
        "description": (
            "Repositorios de práctica para afianzar fundamentos de Python y "
            "Django, y consolidar un flujo de trabajo ordenado con control "
            "de versiones en GitHub."
        ),
        "tags": ["Python", "Django", "Git"],
    },
]

# Líneas que se "escriben" en la terminal animada del hero
TERMINAL_LINES = [
    {"type": "cmd", "text": "whoami"},
    {"type": "out", "text": "piter — aprendiz de programación y ciberseguridad"},
    {"type": "cmd", "text": "cat objetivo.txt"},
    {"type": "out", "text": "convertirme en programador y conseguir un trabajo remoto mejor pagado"},
    {"type": "cmd", "text": "git status"},
    {"type": "out", "text": "practicando con Django, commits activos en GitHub"},
]


def get_portfolio_context():
    """
    Punto único de acceso a los datos para el controlador.
    Devuelve todo lo que las vistas necesitan en un solo diccionario.
    """
    return {
        "profile": PROFILE,
        "skills": SKILLS,
        "projects": PROJECTS,
        "terminal_lines": TERMINAL_LINES,
    }
