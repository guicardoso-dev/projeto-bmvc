import uuid
from app.controllers.repositorio import Repositorio
from app.models.produto import Produto
from app.models.pedido import Pedido
from app.models.usuario import Usuario

PASTA_DB = 'app/controllers/db'


class DataRecord:

    def __init__(self):
        self.__produtos = Repositorio(f'{PASTA_DB}/produtos.json', Produto)
        self.__pedidos = Repositorio(f'{PASTA_DB}/pedidos.json', Pedido)
        self.__usuarios = Repositorio(f'{PASTA_DB}/usuarios.json', Usuario)
        self.__sessoes = {}

    @property
    def produtos(self):
        return self.__produtos

    @property
    def pedidos(self):
        return self.__pedidos

    def autenticar(self, username, senha):
        for usuario in self.__usuarios.listar():
            if usuario.username == username and usuario.verificar_senha(senha):
                session_id = str(uuid.uuid4())
                self.__sessoes[session_id] = usuario
                return session_id
        return None

    def usuario_da_sessao(self, session_id):
        return self.__sessoes.get(session_id)

    def encerrar_sessao(self, session_id):
        self.__sessoes.pop(session_id, None)
