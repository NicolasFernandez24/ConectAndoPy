from app.data.servicios import Servicio
from conexion.PoolCursor import PoolCursor
from logger.logger import log

class ServiciosDAO:
  
    @classmethod
    def insert(cls, alojamiento_id, servicio):
        with PoolCursor() as cursor:
            query = "INSERT INTO servicios (alojamiento_id, servicio) VALUES (%s, %s) RETURNING id"
            cursor.execute(query, (alojamiento_id, servicio))
            id_servicio = cursor.fetchone()[0]
            log.info(f"Servicio insertado: {servicio}, ID: {id_servicio}")
            return id_servicio
    
    @classmethod
    def update(cls, alojamiento_id, servicio):
        with PoolCursor() as cursor:
            query = "INSERT INTO servicios (alojamiento_id, servicio) VALUES (%s, %s) RETURNING id"
            cursor.execute(query, (alojamiento_id, servicio))
            id_servicio = cursor.fetchone()[0]
            log.info(f"Servicio actualizado: {servicio}, ID: {id_servicio}")
            return id_servicio
        
    @staticmethod
    def get_by_alojamiento_id(alojamiento_id):
        with PoolCursor() as cursor:
            cursor.execute('SELECT id, servicio FROM servicios WHERE alojamiento_id=%s', (alojamiento_id,))
            rows = cursor.fetchall()
            return [Servicio(id=row[0], alojamiento_id=alojamiento_id, servicio=row[2]) for row in rows]
    
    @classmethod
    def delete_by_alojamiento_id(cls, alojamiento_id):
        with PoolCursor() as cursor:
            query = "DELETE FROM servicios WHERE alojamiento_id = %s"
            cursor.execute(query, (alojamiento_id,))
            log.info(f"Servicios eliminados para el alojamiento ID: {alojamiento_id}")
    @staticmethod
    def update_servicio_alojamiento_id(servicio_id, alojamiento_id):
        with PoolCursor() as cursor:
            cursor.execute(
                'UPDATE servicios SET alojamiento_id=%s WHERE id=%s',
                (alojamiento_id, servicio_id)
            )
            log.info(f'Servicio con id {servicio_id} actualizado con alojamiento_id {alojamiento_id}')
    
    @staticmethod
    def get_by_ids(ids):
        try:
            ids_tuple = tuple(ids)  # Convertir la lista de IDs a una tupla para el uso en la consulta SQL
            query = 'SELECT id, servicio FROM servicios WHERE id IN %s'
            with PoolCursor() as cursor:
                cursor.execute(query, (ids_tuple,))
                rows = cursor.fetchall()
                # Convertir los resultados en objetos Servicio si es necesario
                return [Servicio(id=row[0], servicio=row[1]) for row in rows]
        except Exception as e:
            log.error(f"Error al obtener servicios: {str(e)}")
            raise Exception(f"Error al obtener servicios: {str(e)}")