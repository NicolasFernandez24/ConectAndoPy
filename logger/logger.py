import logging

# Configuración del logger
logging.basicConfig(level=logging.DEBUG,
                    format='%(asctime)s: %(levelname)s [%(filename)s:%(lineno)s] %(message)s',
                    datefmt='%I:%M:%S %p',
                    handlers=[
                        logging.FileHandler('capa_datos.log'),
                        logging.StreamHandler()
                    ])

# Crear un logger con el nombre del módulo actual
log = logging.getLogger(__name__)
