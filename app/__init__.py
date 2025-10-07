from flask import Flask
from flask_cors import CORS

def create_app():
    app = Flask(__name__)
    app.config.from_object('app.config.Config')  # Carga la configuración

    CORS(app)  # Configuración de CORS

    with app.app_context():
        # Importar rutas
        from . import routes

    return app
