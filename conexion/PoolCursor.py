
from conexion.conexion import Conexion
from logger.logger import log
class PoolCursor:
    def __init__(self):
        self._cursor = None
        self._connection = None

    def __enter__(self):
        try:
            log.debug(f'Inicio del contexto de cursor')
            self._connection = Conexion.connect()
            self._cursor = self._connection.cursor()
            return self._cursor
        except Exception as e:
            log.error(f"Ocurrió un error al iniciar el contexto de cursor: {e}")
            raise

    def __exit__(self, exc_type, exc_val, exc_tb):
        try:
            log.debug(f'Final del contexto de cursor')
            if exc_val:
                self._connection.rollback()
                log.error(f'Ocurrió un error: {exc_val} {exc_type} {exc_tb}')
            else:
                self._connection.commit()
                log.debug(f'Commit de la transacción')
        finally:
            if self._cursor:
                self._cursor.close()
            if self._connection:
                Conexion.disconnect(self._connection)
