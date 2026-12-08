from datetime import datetime
from app.models.entidade import Entidade


class Pedido(Entidade):

    ETAPAS = ('Recebido', 'Em preparo', 'Pronto', 'Entregue')

    def __init__(self, id, cliente, produto, preco_unitario, quantidade, status='Recebido', horario=None):
        super().__init__(id)
        if not cliente.strip():
            raise ValueError('Informe o nome do cliente.')
        if not str(quantidade).isdigit() or not 1 <= int(quantidade) <= 20:
            raise ValueError('A quantidade deve estar entre 1 e 20.')
        self.__cliente = cliente.strip()[:40]
        self.__produto = produto
        self.__preco_unitario = float(preco_unitario)
        self.__quantidade = int(quantidade)
        self.__status = status
        self.__horario = horario or datetime.now().strftime('%H:%M')

    @classmethod
    def novo(cls, id, cliente, produto, quantidade):
        if produto is None:
            raise ValueError('Produto não encontrado.')
        return cls(id, cliente, produto.nome, produto.preco, quantidade)

    @property
    def cliente(self):
        return self.__cliente

    @property
    def status(self):
        return self.__status

    @property
    def total(self):
        return self.__preco_unitario * self.__quantidade

    def avancar(self):
        posicao = self.ETAPAS.index(self.__status)
        if posicao < len(self.ETAPAS) - 1:
            self.__status = self.ETAPAS[posicao + 1]

    def to_dict(self):
        return {
            'id': self.id,
            'cliente': self.__cliente,
            'produto': self.__produto,
            'preco_unitario': self.__preco_unitario,
            'quantidade': self.__quantidade,
            'status': self.__status,
            'horario': self.__horario,
        }
