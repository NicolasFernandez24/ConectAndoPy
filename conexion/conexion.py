from logger.logger import log
from psycopg2 import pool as bd
import sys

class Conexion:
    _DATABASE = 'ConectAndo'
    _USERNAME = 'postgres'
    _PASSWORD = 'Nicolas2657'
    _DB_PORT = '5432'
    _HOST = '127.0.0.1'
    _MIN = 1
    _MAX = 5
    _pool = None

    @classmethod
    def obtenerPool(cls):
        if cls._pool is None:
            try:
                cls._pool = bd.SimpleConnectionPool(
                    cls._MIN, cls._MAX,
                    host=cls._HOST, user=cls._USERNAME,
                    password=cls._PASSWORD, port=cls._DB_PORT,
                    database=cls._DATABASE,
                    client_encoding='UTF8'  # Asegurarse de que la conexión use UTF-8
                )
                log.debug(f"La conexión es exitosa: {cls._pool}")
                return cls._pool
            except Exception as e:
                log.error(f"Ocurrió un error al obtener el pool de conexiones: {e}")
                sys.exit()
        else:
            return cls._pool
        
    @classmethod
    def connect(cls):
        try:
            conexion = cls.obtenerPool().getconn()
            log.debug(f"La conexión obtenida del pool: {conexion}")
            return conexion
        except Exception as e:
            log.error(f"Ocurrió un error al obtener una conexión del pool: {e}")
            raise

    @classmethod
    def disconnect(cls, conexion):
        try:
            cls.obtenerPool().putconn(conexion)
            log.debug(f"La conexión regresa al pool: {conexion}")
        except Exception as e:
            log.error(f"Ocurrió un error al devolver la conexión al pool: {e}")
            raise

    @classmethod
    def cerrarConexiones(cls):
        try:
            cls.obtenerPool().closeall()
            log.debug("Todas las conexiones han sido cerradas")
        except Exception as e:
            log.error(f"Ocurrió un error al cerrar todas las conexiones: {e}")
            raise