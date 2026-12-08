import hashlib
from app.models.entidade import Entidade


class Usuario(Entidade):

    def __init__(self, id, username, senha_hash):
        super().__init__(id)
        self.__username = username
        self.__senha_hash = senha_hash

    @property
    def username(self):
        return self.__username

    @staticmethod
    def gerar_hash(senha):
        return hashlib.sha256(senha.encode()).hexdigest()

    def verificar_senha(self, senha):
        return self.gerar_hash(senha) == self.__senha_hash

    def to_dict(self):
        return {'id': self.id, 'username': self.__username, 'senha_hash': self.__senha_hash}
