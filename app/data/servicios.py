class Servicio:
    def __init__(self, id=None, alojamiento_id=None, servicio=None):
        self._id = id
        self._alojamiento_id = alojamiento_id
        self._servicio = servicio

    def __str__(self):
        return f'Servicio: {self._id} {self._alojamiento_id} {self._servicio}'

    @property
    def id(self):
        return self._id

    @id.setter
    def id(self, id):
        self._id = id

    @property
    def alojamiento_id(self):
        return self._alojamiento_id

    @alojamiento_id.setter
    def alojamiento_id(self, alojamiento_id):
        self._alojamiento_id = alojamiento_id

    @property
    def servicio(self):
        return self._servicio

    @servicio.setter
    def servicio(self, servicio):
        self._servicio = servicio
