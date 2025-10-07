class Alojamiento:
    def __init__(self, id=None, nombre=None, fotos=None, servicios=None, direccion=None, fecha_inicio=None, fecha_fin=None, redes_sociales=None, capacidad=None, cantidad_habitaciones=None, logo=None, paginas_web=None, tipo=None, zona=None):
        self._id = id
        self._nombre = nombre
        self._fotos = fotos
        self._servicios = servicios
        self._direccion = direccion
        self._fecha_inicio = fecha_inicio
        self._fecha_fin = fecha_fin
        self._redes_sociales = redes_sociales
        self._capacidad = capacidad
        self._cantidad_habitaciones = cantidad_habitaciones
        self._logo = logo
        self._paginas_web = paginas_web
        self._tipo = tipo  
        self._zona = zona

    def __str__(self):
        return (f'Alojamiento: {self._id} {self._nombre} {self._fotos} {self._servicios} '
                f'{self._direccion} Desde {self._fecha_inicio} hasta {self._fecha_fin} {self._redes_sociales} '
                f'{self._capacidad} {self._cantidad_habitaciones} {self._logo} {self._paginas_web} {self._tipo} {self._zona}')

    @property
    def id(self):
        return self._id

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, nombre):
        self._nombre = nombre

    @property
    def fotos(self):
        return self._fotos

    @fotos.setter
    def fotos(self, fotos):
        self._fotos = fotos

    @property
    def servicios(self):
        return self._servicios

    @servicios.setter
    def servicios(self, servicios):
        self._servicios = servicios

    @property
    def direccion(self):
        return self._direccion

    @direccion.setter
    def direccion(self, descripcion):
        self._direccion = descripcion

    @property
    def fecha_inicio(self):
        return self._fecha_inicio

    @fecha_inicio.setter
    def fecha_inicio(self, fecha_inicio):
        self._fecha_inicio = fecha_inicio

    @property
    def fecha_fin(self):
        return self._fecha_fin

    @fecha_fin.setter
    def fecha_fin(self, fecha_fin):
        self._fecha_fin = fecha_fin

    @property
    def redes_sociales(self):
        return self._redes_sociales

    @redes_sociales.setter
    def redes_sociales(self, redes_sociales):
        self._redes_sociales = redes_sociales

    @property
    def capacidad(self):
        return self._capacidad

    @capacidad.setter
    def capacidad(self, capacidad):
        self._capacidad = capacidad

    @property
    def cantidad_habitaciones(self):
        return self._cantidad_habitaciones

    @cantidad_habitaciones.setter
    def cantidad_habitaciones(self, cantidad_habitaciones):
        self._cantidad_habitaciones = cantidad_habitaciones

    @property
    def logo(self):
        return self._logo

    @logo.setter
    def logo(self, logo):
        self._logo = logo

    @property
    def paginas_web(self):
        return self._paginas_web

    @paginas_web.setter
    def paginas_web(self, paginas_web):
        self._paginas_web = paginas_web

    @property
    def tipo(self):
        return self._tipo

    @tipo.setter
    def tipo(self, tipo):
        self._tipo = tipo

    @property
    def zona(self):
        return self._zona

    @zona.setter
    def zona(self, zona):
        self._zona = zona
