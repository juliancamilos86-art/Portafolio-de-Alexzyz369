"""
app.py
------
Capa CONTROLADOR del proyecto (patrón MVC).

Responsabilidad única: recibir peticiones HTTP, pedirle los datos
al MODELO (models/portfolio_data.py) y entregárselos a la VISTA
correspondiente (templates/*.html) para que se renderice.

No contiene HTML ni datos "quemados": si necesitas cambiar el
contenido del portafolio, edita models/portfolio_data.py.
Si necesitas cambiar el diseño, edita templates/ y static/.
"""

from flask import Flask, render_template
from models.portfolio_data import get_portfolio_context

app = Flask(__name__)


@app.route("/")
def home():
    """Página principal del portafolio."""
    context = get_portfolio_context()
    return render_template("index.html", **context)


@app.errorhandler(404)
def not_found(_error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    # debug=True solo para desarrollo local. En producción usar gunicorn/uwsgi.
    app.run(debug=True)
