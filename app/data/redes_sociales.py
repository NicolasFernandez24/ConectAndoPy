class RedSocial:
    def __init__(self, id=None, alojamiento_id=None, tipo=None, url=None):
        self._id = id
        self._alojamiento_id = alojamiento_id
        self._tipo = tipo
        self._url = url

    def __str__(self):
        return f'RedSocial: {self._id} {self._alojamiento_id} {self._tipo} {self._url}'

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
    def tipo(self):
        return self._tipo

    @tipo.setter
    def tipo(self, tipo):
        self._tipo = tipo

    @property
    def url(self):
        return self._url

    @url.setter
    def url(self, url):
        self._url = url
