from app.models.entidade import Entidade


class Produto(Entidade):

    CATEGORIAS = ('Lanches', 'Porções', 'Bebidas', 'Sobremesas')

    def __init__(self, id, nome, categoria, preco, descricao=''):
        super().__init__(id)
        self.nome = nome
        self.categoria = categoria
        self.preco = preco
        self.descricao = descricao.strip()

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, valor):
        if not valor.strip():
            raise ValueError('O nome do produto é obrigatório.')
        self.__nome = valor.strip()

    @property
    def categoria(self):
        return self.__categoria

    @categoria.setter
    def categoria(self, valor):
        if valor not in self.CATEGORIAS:
            raise ValueError('Categoria inválida.')
        self.__categoria = valor

    @property
    def preco(self):
        return self.__preco

    @preco.setter
    def preco(self, valor):
        try:
            valor = float(str(valor).replace(',', '.'))
        except ValueError:
            raise ValueError('Preço inválido.') from None
        if valor <= 0:
            raise ValueError('O preço deve ser maior que zero.')
        self.__preco = round(valor, 2)

    @property
    def preco_formatado(self):
        return f'R$ {self.__preco:.2f}'.replace('.', ',')

    def to_dict(self):
        return {
            'id': self.id,
            'nome': self.__nome,
            'categoria': self.__categoria,
            'preco': self.__preco,
            'descricao': self.descricao,
        }
