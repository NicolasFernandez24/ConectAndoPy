from app.data.redes_sociales import RedSocial
from conexion.PoolCursor import PoolCursor
from logger.logger import log

class RedesSocialesDAO:
    @classmethod
    def insert(cls, alojamiento_id, red_social):
        with PoolCursor() as cursor:
            query = "INSERT INTO redes_sociales (alojamiento_id, tipo, url) VALUES (%s, %s, %s) RETURNING id"
            cursor.execute(query, (alojamiento_id, red_social['tipo'], red_social['url']))
            id_red_social = cursor.fetchone()[0]
            log.info(f"Red social insertada: {red_social}, ID: {id_red_social}")
            return id_red_social
        
   
    @classmethod
    def update(cls, alojamiento_id, red_social):
        with PoolCursor() as cursor:
            query = "INSERT INTO redes_sociales (alojamiento_id, tipo, url) VALUES (%s, %s, %s) RETURNING id"
            cursor.execute(query, (alojamiento_id, red_social['tipo'], red_social['url']))
            id_red_social = cursor.fetchone()[0]
            log.info(f"Red social actualizada: {red_social}, ID: {id_red_social}")
            return id_red_social

    
    @staticmethod
    def get_by_alojamiento_id(alojamiento_id):
        with PoolCursor() as cursor:
            cursor.execute('SELECT id, tipo, url FROM redes_sociales WHERE alojamiento_id=%s', (alojamiento_id,))
            rows = cursor.fetchall()
            return [RedSocial(id=row[0], alojamiento_id=alojamiento_id, tipo=row[2], url=row[3]) for row in rows]
    
    @classmethod
    def delete_by_alojamiento_id(cls, alojamiento_id):
        with PoolCursor() as cursor:
            query = "DELETE FROM redes_sociales WHERE alojamiento_id = %s"
            cursor.execute(query, (alojamiento_id,))
            log.info(f"Redes sociales eliminadas para el alojamiento ID: {alojamiento_id}")

    @staticmethod
    def update_red_social_alojamiento_id(red_social_id, alojamiento_id):
        with PoolCursor() as cursor:
            cursor.execute(
                'UPDATE redes_sociales SET alojamiento_id=%s WHERE id=%s',
                (alojamiento_id, red_social_id)
            )
            log.info(f'Red social con id {red_social_id} actualizada con alojamiento_id {alojamiento_id}')
    @staticmethod
    def get_by_ids(ids):
        try:
            ids_tuple = tuple(ids)  # Convertir la lista de IDs a una tupla para la consulta SQL
            query = 'SELECT id, tipo, url FROM redes_sociales WHERE id IN %s'  # Cambia la consulta para seleccionar las columnas correctas
            with PoolCursor() as cursor:
                cursor.execute(query, (ids_tuple,))
                rows = cursor.fetchall()
                
                # Ajusta la creación de RedSocial según las columnas que realmente estás seleccionando
                return [RedSocial(id=row[0], tipo=row[1], url=row[2]) for row in rows]
        except Exception as e:
            log.error(f"Error al obtener redes sociales: {str(e)}")
            raise Exception(f"Error al obtener redes sociales: {str(e)}")