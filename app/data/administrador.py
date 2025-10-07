class Administrador:
    def __init__(self, id=None, username=None, password=None):
        self._id = id
        self._username = username
        self._password = password

    def __str__(self):
        return (f'Administrador: {self._id} {self._username} {self._password}')

    @property
    def id(self):
        return self._id

    @property
    def username(self):
        return self._username

    @username.setter
    def username(self, username):
        self._username = username

    @property
    def password(self):
        return self._password

    @password.setter
    def password(self, password):
        self._password = password

    def to_dict(self):
        return {
            'id': self._id,
            'username': self._username,
            'password': self._password
        }
