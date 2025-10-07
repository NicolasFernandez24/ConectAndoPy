from app.data.administrador import Administrador
from conexion.PoolCursor import PoolCursor

class AdministradorDAO:
    
    @staticmethod
    def select():
        query = 'SELECT id, username, password FROM administradores'
        with PoolCursor() as cursor:
            cursor.execute(query)
            rows = cursor.fetchall()
            return [Administrador(id=row[0], username=row[1], password=row[2]) for row in rows]
    
    @staticmethod
    def get_administrador_by_id(administrador_id):
        query = 'SELECT id, username, password FROM administradores WHERE id = %s'
        with PoolCursor() as cursor:
            cursor.execute(query, (administrador_id,))
            row = cursor.fetchone()
            if row:
                return Administrador(id=row[0], username=row[1], password=row[2])
            return None
    
    @staticmethod
    def insert(administrador):
        query = '''
        INSERT INTO administradores (username, password)
        VALUES (%s, %s)
        '''
        with PoolCursor() as cursor:
            cursor.execute(query, (administrador.username, administrador.password))
            return cursor.rowcount
    
    @staticmethod
    def update(administrador):
        query = '''
        UPDATE administradores
        SET username = %s, password = %s
        WHERE id = %s
        '''
        with PoolCursor() as cursor:
            cursor.execute(query, (administrador.username, administrador.password, administrador.id))
            return cursor.rowcount
    
    @staticmethod
    def delete(administrador_id):
        query = 'DELETE FROM administradores WHERE id = %s'
        with PoolCursor() as cursor:
            cursor.execute(query, (administrador_id,))
            return cursor.rowcount

    @staticmethod
    def get_by_username(username):
        query = "SELECT id, username, password FROM administradores WHERE username = %s"
        with PoolCursor() as cursor:
            cursor.execute(query, (username,))
            result = cursor.fetchone()
            if result:
                return Administrador(id=result[0], username=result[1], password=result[2])
            return None