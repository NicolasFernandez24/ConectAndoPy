from flask import Flask, Blueprint, request, jsonify
from flask_cors import CORS  
from app.DAO.alojamientoDAO import AlojamientoDAO
from app.data.alojamiento import Alojamiento
from app.DAO.redes_socialesDAO import RedesSocialesDAO
from app.DAO.serviciosDAO import ServiciosDAO
from werkzeug.security import check_password_hash
from flask_jwt_extended import create_access_token
from app.DAO.administradorDAO import AdministradorDAO
import bcrypt
from logger.logger import log
import os
from werkzeug.utils import secure_filename
from datetime import datetime
import json
from app.data.servicios import Servicio
from app.data.redes_sociales import RedSocial

routes = Blueprint('routes', __name__)
UPLOAD_FOLDER = r'C:\Users\Equipo\Desktop\ConecAndo\ConectAndo\src\assets'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif','jfif'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

app = Flask(__name__)
CORS(app)  
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@routes.route('/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    
    administrador = AdministradorDAO.get_by_username(username)
    
    if administrador:
        # Verificar la contraseña usando bcrypt
        if bcrypt.checkpw(password.encode('utf-8'), administrador.password.encode('utf-8')):
            access_token = create_access_token(identity=administrador.id)
            return jsonify(access_token=access_token), 200
        else:
            return jsonify({'message': 'Invalid credentials'}), 401
    else:
        return jsonify({'message': 'Invalid credentials'}), 401
    
@routes.route('/alojamientos', methods=['GET'])
def get_alojamientos():
    try:
        alojamientos = AlojamientoDAO.select()
        alojamientos_list = []
        
        for alojamiento in alojamientos:
            servicios_ids = alojamiento.servicios if alojamiento.servicios else []
            redes_sociales_ids = alojamiento.redes_sociales if alojamiento.redes_sociales else []
            
            # Obtener detalles de servicios
            servicios = ServiciosDAO.get_by_ids(servicios_ids) if servicios_ids else []

            # Obtener detalles de redes sociales
            redes_sociales = RedesSocialesDAO.get_by_ids(redes_sociales_ids) if redes_sociales_ids else []

            alojamiento_data = alojamiento.__dict__.copy()
            alojamiento_data['servicios'] = [servicio.__dict__ for servicio in servicios]
            alojamiento_data['redes_sociales'] = [red.__dict__ for red in redes_sociales]

            alojamientos_list.append(alojamiento_data)
       
        
        return jsonify(alojamientos_list), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@routes.route('/alojamientos/<int:id>', methods=['GET'])
def get_alojamiento_by_id(id):
    try:
        alojamiento = AlojamientoDAO.get_alojamiento_by_id(id)
        if alojamiento:
            servicios_ids = alojamiento.servicios if alojamiento.servicios else []
            redes_sociales_ids = alojamiento.redes_sociales if alojamiento.redes_sociales else []

            # Obtener detalles de servicios
            servicios = ServiciosDAO.get_by_ids(servicios_ids) if servicios_ids else []

            # Obtener detalles de redes sociales
            redes_sociales = RedesSocialesDAO.get_by_ids(redes_sociales_ids) if redes_sociales_ids else []

            alojamiento_data = alojamiento.__dict__.copy()
            alojamiento_data['servicios'] = [servicio.__dict__ for servicio in servicios]
            alojamiento_data['redes_sociales'] = [red.__dict__ for red in redes_sociales]

            return jsonify(alojamiento_data), 200
        else:
            return jsonify({'message': 'Alojamiento no encontrado'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    
@routes.route('/alojamientos', methods=['POST'])
def create_alojamiento():
    try:
        if request.content_type == 'application/json':
            data = request.json
        else:
            data = request.form

        # Conversión de cadenas JSON a estructuras de datos Python
        servicios = json.loads(data.get('servicios', '[]'))
        redes_sociales = json.loads(data.get('redes_sociales', '[]'))

        # Inicializa listas para los IDs
        servicios_ids = []
        redes_sociales_ids = []

        # Manejo de archivos de fotos
        fotos_paths = []
        if 'fotos' in request.files:
            files = request.files.getlist('fotos')
            for file in files:
                if file and allowed_file(file.filename):
                    filename = secure_filename(file.filename)
                    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                    file.save(filepath)
                    fotos_paths.append(filename)
        
        # Convertir la lista de rutas de fotos a una cadena compatible con PostgreSQL array
        fotos_pg_array = '{' + ','.join(f'"{path}"' for path in fotos_paths) + '}'
        
        # Crear el objeto Alojamiento y obtener el ID del alojamiento insertado
        alojamiento_data = {
            'nombre': data.get('nombre'),
            'fotos': fotos_pg_array,  # Guardar las rutas de las fotos como un array de PostgreSQL
            'servicios': '{}',  # Inicialmente vacío
            'direccion': data.get('direccion'),
            'fecha_inicio': data.get('fecha_inicio'),
            'fecha_fin': data.get('fecha_fin'),
            'redes_sociales': '{}',  # Inicialmente vacío
            'capacidad': data.get('capacidad'),
            'cantidad_habitaciones': data.get('cantidad_habitaciones'),
            'logo': data.get('logo'),
            'paginas_web': data.get('paginas_web'),
            'tipo': data.get('tipo'),
            'zona': data.get('zona')  # Agregar zona aquí
        }

        alojamiento = Alojamiento(**alojamiento_data)
        alojamiento_id = AlojamientoDAO.insert(alojamiento)
        
        if not alojamiento_id:
            return jsonify({'message': 'Error al crear alojamiento'}), 400

        # Insertar servicios asociados
        for servicio in servicios:
            id_servicio = ServiciosDAO.insert(alojamiento_id, servicio)
            if id_servicio:  # Asegúrate de que id_servicio no sea None o vacío
                servicios_ids.append(id_servicio)
        servicios_ids_str = '{' + ','.join(map(str, servicios_ids)) + '}' if servicios_ids else '{}'

        # Insertar redes sociales asociadas
        for red_social in redes_sociales:
            id_red_social = RedesSocialesDAO.insert(alojamiento_id, red_social)
            if id_red_social:  # Asegúrate de que id_red_social no sea None o vacío
                redes_sociales_ids.append(id_red_social)
        redes_sociales_ids_str = '{' + ','.join(map(str, redes_sociales_ids)) + '}' if redes_sociales_ids else '{}'
        log.info(f"Redes sociales IDs: {redes_sociales_ids_str}")
        
        # Actualizar el alojamiento con los IDs de servicios y redes sociales
        AlojamientoDAO.update_servicios_redes_sociales(alojamiento_id, servicios_ids_str, redes_sociales_ids_str)

        return jsonify({'message': 'Alojamiento creado exitosamente'}), 201
    except Exception as e:
        log.error(f"Error al crear alojamiento: {str(e)}")
        return jsonify({'error': str(e)}), 500

    
@routes.route('/alojamientos/<int:id>', methods=['PUT'])
def update_alojamiento(id):
    try:
        if request.content_type == 'application/json':
            data = request.json
        else:
            data = request.form

        # Obtener el alojamiento existente
        alojamiento = AlojamientoDAO.get_alojamiento_by_id(id)
        if not alojamiento:
            return jsonify({'error': 'Alojamiento no encontrado'}), 404

        # Procesar fotos
        fotos_paths = alojamiento.fotos if alojamiento.fotos else []
        if 'fotos' in request.files:
            files = request.files.getlist('fotos')
            for file in files:
                if file and allowed_file(file.filename):
                    filename = secure_filename(file.filename)
                    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                    file.save(filepath)
                    fotos_paths.append(filename)
        fotos_pg_array = '{' + ','.join(f'"{path}"' for path in fotos_paths) + '}' if fotos_paths else None

        # Actualizar solo los campos que están presentes en la solicitud
        alojamiento.nombre = data.get('nombre', alojamiento.nombre)
        alojamiento.direccion = data.get('d', alojamiento.direccion)
        alojamiento.fecha_inicio = data.get('fecha_inicio', alojamiento.fecha_inicio)
        alojamiento.fecha_fin = data.get('fecha_fin', alojamiento.fecha_fin)
        alojamiento.fotos = fotos_pg_array if fotos_paths else alojamiento.fotos
        alojamiento.capacidad = data.get('capacidad', alojamiento.capacidad)
        alojamiento.cantidad_habitaciones = data.get('cantidad_habitaciones', alojamiento.cantidad_habitaciones)
        alojamiento.logo = data.get('logo', alojamiento.logo)
        alojamiento.paginas_web = data.get('paginas_web', alojamiento.paginas_web)
        alojamiento.tipo = data.get('tipo', alojamiento.tipo)
        alojamiento.zona = data.get('zona', alojamiento.zona)

        # Procesar servicios y redes sociales
        nuevos_servicios = json.loads(data.get('servicios', '[]'))
        nuevas_redes_sociales = json.loads(data.get('redes_sociales', '[]'))

        # Aquí necesitamos eliminar los servicios y redes sociales actuales para evitar duplicados
        ServiciosDAO.delete_by_alojamiento_id(id)
        RedesSocialesDAO.delete_by_alojamiento_id(id)

        servicios_ids = []
        redes_sociales_ids = []

        for servicio in nuevos_servicios:
            id_servicio = ServiciosDAO.insert(id, servicio)
            if id_servicio:
                servicios_ids.append(id_servicio)
        servicios_ids_str = '{' + ','.join(map(str, servicios_ids)) + '}' if servicios_ids else '{}'

        for red_social in nuevas_redes_sociales:
            id_red_social = RedesSocialesDAO.insert(id, red_social)
            if id_red_social:
                redes_sociales_ids.append(id_red_social)
        redes_sociales_ids_str = '{' + ','.join(map(str, redes_sociales_ids)) + '}' if redes_sociales_ids else '{}'

        # Actualizar el alojamiento en la base de datos
        AlojamientoDAO.update(id, alojamiento)
        AlojamientoDAO.update_servicios_redes_sociales(id, servicios_ids_str, redes_sociales_ids_str)

        return jsonify({'message': 'Alojamiento actualizado exitosamente'}), 200
    except Exception as e:
        log.error(f"Error al actualizar alojamiento: {str(e)}")
        return jsonify({'error': str(e)}), 500



    
@routes.route('/alojamientos/<int:id>', methods=['DELETE'])
def delete_alojamiento(id):
    try:
        rows_affected = AlojamientoDAO.delete(id)
        if rows_affected > 0:
            return jsonify({'message': 'Alojamiento eliminado exitosamente'}), 200
        else:
            return jsonify({'message': 'Error al eliminar alojamiento'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    
@routes.route('/servicios', methods=['GET'])
def get_servicios():
    ids = request.args.get('ids')
    ids_list = list(map(int, ids.split(','))) if ids else []
    try:
        servicios = ServiciosDAO.get_by_ids(ids_list)
        return jsonify([servicio.__dict__ for servicio in servicios]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500
@routes.route('/redes_sociales', methods=['GET'])
def get_redes_sociales():
    ids = request.args.get('ids')
    ids_list = list(map(int, ids.split(','))) if ids else []
    try:
        redes_sociales = RedesSocialesDAO.get_by_ids(ids_list)
        return jsonify([red.__dict__ for red in redes_sociales]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500
