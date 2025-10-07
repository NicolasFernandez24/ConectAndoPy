from flask import Flask
from flask_cors import CORS
import bcrypt
from app.DAO.administradorDAO import AdministradorDAO
from app.data.administrador import Administrador
from flask_jwt_extended import JWTManager
def create_app():
    app = Flask(__name__)
    app.config.from_object('app.config.Config')  # Carga la configuración

    CORS(app)  # Configuración de CORS
    app.config['JWT_SECRET_KEY'] = 'nico'  # Cambia esto a una clave secreta fuerte
    jwt = JWTManager(app) 
    with app.app_context():
        # Importar y registrar rutas
        from app.routes import routes
        app.register_blueprint(routes)

   
    return app

def create_admin(username, password):
    try:
        # Verificar si el administrador ya existe
        existing_admin = AdministradorDAO.get_by_username(username)
        if existing_admin:
            print('Administrador ya existe')
            return

        # Hash the password
        hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

        # Create an Administrador instance
        admin = Administrador(username=username, password=hashed_password.decode('utf-8'))

        # Insert the admin into the database
        result = AdministradorDAO.insert(admin)
        if result > 0:
            print('Administrador creado exitosamente')
        else:
            print('Error al crear el administrador')
    except Exception as e:
        print(f'Error al crear el administrador: {e}')

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
