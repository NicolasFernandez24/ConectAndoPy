from datetime import timedelta

class Config:
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = 'postgresql://postgres:Nicolas2657@localhost/ConecAndo'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Configuración para JWT
    JWT_SECRET_KEY = 'nico'  # Cambia esto por una clave secreta fuerte
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(days=1) 