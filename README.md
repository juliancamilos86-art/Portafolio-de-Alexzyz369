# Portafolio de Piter (alexzyz369)

Portafolio personal reorganizado en arquitectura **MVC (Modelo–Vista–Controlador)** usando **Flask**.

## Estructura del proyecto

```
portafolio/
├── app.py                     # CONTROLADOR: rutas y lógica de request/response
├── models/
│   ├── __init__.py
│   └── portfolio_data.py      # MODELO: perfil, habilidades, proyectos (los datos)
├── templates/
│   ├── base.html              # VISTA: layout compartido (header, footer, scripts)
│   ├── index.html             # VISTA: página principal
│   └── 404.html               # VISTA: página de error
├── static/
│   ├── css/style.css          # Estilos (idénticos al diseño original)
│   └── js/terminal.js         # Animación de la terminal
├── requirements.txt
├── .gitignore
└── README.md
```

**Por qué esto es MVC:**
- **Modelo** (`models/portfolio_data.py`): toda la información (nombre, habilidades, proyectos, contacto) vive aquí, separada del HTML. Para actualizar tu portafolio, edita solo este archivo.
- **Vista** (`templates/`): el HTML usa Jinja2 para recorrer los datos (`{% for %}`) en vez de tenerlos escritos a mano. No contiene lógica de negocio.
- **Controlador** (`app.py`): recibe la petición HTTP, pide los datos al modelo y elige qué vista renderizar. No contiene HTML ni datos.

## Requisitos

- Python 3.10+
- pip

## Instalación y ejecución local

```bash
# 1. Clonar el repositorio (o entrar a la carpeta si ya lo tienes)
git clone https://github.com/juliancamilos86-art/Portafolio-de-Alexzyz369.git
cd Portafolio-de-Alexzyz369

# 2. Crear entorno virtual
python -m venv venv

# 3. Activarlo
source venv/bin/activate        # Linux / macOS
venv\Scripts\activate           # Windows

# 4. Instalar dependencias
pip install -r requirements.txt

# 5. Ejecutar el servidor de desarrollo
python app.py
```

Abre `http://127.0.0.1:5000` en el navegador.

## Cómo actualizar el contenido

- Cambiar texto, habilidades o proyectos → edita `models/portfolio_data.py`.
- Cambiar el diseño (colores, layout) → edita `static/css/style.css`.
- Cambiar la estructura del HTML → edita `templates/`.

No necesitas tocar `app.py` para actualizar contenido.

## Subir el proyecto a GitHub

Si es la primera vez que subes este proyecto (repositorio vacío en GitHub):

```bash
cd portafolio
git init
git add .
git commit -m "Reorganizacion del portafolio en arquitectura MVC (Flask)"
git branch -M main
git remote add origin https://github.com/juliancamilos86-art/Portafolio-de-Alexzyz369.git
git push -u origin main
```

Si el repositorio remoto ya tiene contenido (por ejemplo, el HTML original que ya subiste) y quieres reemplazarlo por esta versión MVC:

```bash
cd portafolio
git init
git remote add origin https://github.com/juliancamilos86-art/Portafolio-de-Alexzyz369.git
git fetch origin
git checkout -b main origin/main   # trae lo que ya existe en GitHub
git add .
git commit -m "Reorganizacion del portafolio en arquitectura MVC (Flask)"
git push origin main
```

Para futuros cambios, el flujo normal es:

```bash
git add .
git commit -m "Descripcion del cambio"
git push
```

## Despliegue en producción

Este proyecto está listo para desplegarse en servicios como **Render**, **Railway** o **PythonAnywhere** (gratuitos y suficientes para un portafolio). Pasos generales para Render:

1. Sube el proyecto a GitHub (ver arriba).
2. En Render, crea un **Web Service** nuevo y conéctalo a tu repositorio.
3. Comando de build: `pip install -r requirements.txt`
4. Comando de arranque: `gunicorn app:app` (agrega `gunicorn` a `requirements.txt` antes de desplegar).
5. Render te dará una URL pública (`https://tu-proyecto.onrender.com`).

6. 
