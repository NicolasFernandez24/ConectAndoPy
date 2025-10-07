import json
from conexion.PoolCursor import PoolCursor
from logger.logger import log
from app.data.alojamiento import Alojamiento

class AlojamientoDAO:
    _SELECT = 'SELECT * FROM alojamiento ORDER BY id'
    _INSERT = ('INSERT INTO alojamiento (nombre, fotos, servicios, direccion, fecha_inicio, fecha_fin, redes_sociales, capacidad, cantidad_habitaciones, logo, paginas_web, tipo, zona) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s) RETURNING id;')
    _UPDATE = ('UPDATE alojamiento SET nombre=%s, fotos=%s, servicios=%s, direccion=%s, fecha_inicio=%s, fecha_fin=%s, redes_sociales=%s, capacidad=%s, cantidad_habitaciones=%s, logo=%s, paginas_web=%s, tipo=%s, zona=%s WHERE id=%s')
    _DELETE = 'DELETE FROM alojamiento WHERE id=%s'
    _SELECT_BY_ID = 'SELECT * FROM alojamiento WHERE id=%s'

    @classmethod
    def select(cls):
        with PoolCursor() as cursor:
            cursor.execute(cls._SELECT)
            resultado = cursor.fetchall()
            alojamientos = [
                Alojamiento(
                    id=r[0],
                    tipo=r[1],
                    nombre=r[2],
                    direccion=r[3],
                    capacidad=r[4],
                    logo=r[5],
                    paginas_web=r[6],
                    cantidad_habitaciones=r[7],
                    fotos=r[8],
                    fecha_inicio=r[9],
                    fecha_fin=r[10],
                    servicios=r[11] if r[11] else [],  # Ahora servicios es una lista de enteros
                    redes_sociales=r[12] if r[12] else [],  # Ahora redes_sociales es una lista de enteros
                    zona=r[13]
                ) for r in resultado
            ]
            return alojamientos

    @classmethod
    def insert(cls, alojamiento):
        with PoolCursor() as cursor:
            valores = (
                alojamiento.nombre,
                alojamiento.fotos or None,
                alojamiento.servicios or None,
                alojamiento.direccion,
                alojamiento.fecha_inicio,
                alojamiento.fecha_fin,
                alojamiento.redes_sociales or None,
                alojamiento.capacidad or None,
                alojamiento.cantidad_habitaciones,
                alojamiento.logo or None,
                alojamiento.paginas_web or None,
                alojamiento.tipo,
                alojamiento.zona
            )
            cursor.execute(cls._INSERT, valores)
            # Obtener el ID recién insertado
            alojamiento_id = cursor.fetchone()[0]
            log.info(f'Alojamiento insertado: {alojamiento}')
            return alojamiento_id

    @classmethod
    def update(cls, id, alojamiento):
        try:
            with PoolCursor() as cursor:
                cursor.execute(cls._UPDATE, (
                    alojamiento.nombre or None, 
                    alojamiento.fotos or None, 
                    alojamiento.servicios or None, 
                    alojamiento.direccion or None,
                    alojamiento.fecha_inicio or None, 
                    alojamiento.fecha_fin or None, 
                    alojamiento.redes_sociales or None,
                    alojamiento.capacidad if alojamiento.capacidad != 'null' else None,
                    alojamiento.cantidad_habitaciones if alojamiento.cantidad_habitaciones != 'null' else None, 
                    alojamiento.logo or None, 
                    alojamiento.paginas_web if alojamiento.paginas_web != 'null' else None, 
                    alojamiento.tipo or None, 
                    alojamiento.zona or None, 
                    id
                ))
                return cursor.rowcount > 0
        except Exception as e:
            log.error(f"Error al actualizar alojamiento: {str(e)}")
            raise


    @classmethod
    def delete(cls, id_alojamiento):
        with PoolCursor() as cursor:
            cursor.execute(cls._DELETE, (id_alojamiento,))
            log.debug(f'Alojamiento eliminado con id: {id_alojamiento}')
            return cursor.rowcount

    @classmethod
    def get_alojamiento_by_id(cls, id_alojamiento):
        with PoolCursor() as cursor:
            cursor.execute(cls._SELECT_BY_ID, (id_alojamiento,))
            r = cursor.fetchone()
            if r:
                alojamiento = Alojamiento(
                    id=r[0],
                    tipo=r[1],
                    nombre=r[2],
                    direccion=r[3],
                    capacidad=r[4],
                    logo=r[5],
                    paginas_web=r[6],
                    cantidad_habitaciones=r[7],
                    fotos=r[8],
                    fecha_inicio=r[9],
                    fecha_fin=r[10],
                    servicios=r[11] if r[11] else [],  # Ahora servicios es una lista de enteros
                    redes_sociales=r[12] if r[12] else [],  # Ahora redes_sociales es una lista de enteros
                    zona=r[13]
                )
                return alojamiento
            else:
                return None
    @classmethod
    def update_servicios_redes_sociales(cls, alojamiento_id, servicios_ids_str, redes_sociales_ids_str):
     
        _UPDATE = """
        UPDATE alojamiento
        SET servicios = %s, redes_sociales = %s
        WHERE id = %s
        """
        with PoolCursor() as cursor:
            cursor.execute(_UPDATE, (servicios_ids_str, redes_sociales_ids_str, alojamiento_id))
            log.info(f'Alojamiento actualizado con servicios y redes sociales: {alojamiento_id}')