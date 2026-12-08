from bottle import template, redirect, request, response
from app.controllers.datarecord import DataRecord
from app.models.produto import Produto
from app.models.pedido import Pedido


class Application:

    def __init__(self, sio):
        self.__model = DataRecord()
        self.__sio = sio
        self.pages = {
            'inicio': self.inicio,
            'cardapio': self.cardapio,
            'acompanhar': self.acompanhar,
            'portal': self.portal,
            'produtos': self.produtos,
            'cozinha': self.cozinha,
        }

    def render(self, page, parameter=None):
        content = self.pages.get(page, self.inicio)
        return content() if parameter is None else content(parameter)

    def exibir(self, pagina, **dados):
        return template(f'app/views/html/{pagina}', usuario=self.usuario_logado(), **dados)

    def usuario_logado(self):
        return self.__model.usuario_da_sessao(request.get_cookie('session_id'))

    def exigir_login(self):
        if not self.usuario_logado():
            redirect('/portal')

    # Páginas

    def inicio(self):
        return self.exibir('inicio')

    def cardapio(self, erro=None):
        return self.exibir('cardapio', produtos=self.__model.produtos.listar(),
                           categorias=Produto.CATEGORIAS, erro=erro)

    def acompanhar(self):
        return self.exibir('acompanhar')

    def portal(self):
        return self.exibir('portal', erro=request.query.erro)

    def produtos(self, id_produto=None, erro=None):
        self.exigir_login()
        editando = self.__model.produtos.buscar(id_produto) if id_produto else None
        return self.exibir('produtos', produtos=self.__model.produtos.listar(),
                           categorias=Produto.CATEGORIAS, editando=editando, erro=erro)

    def cozinha(self):
        self.exigir_login()
        return self.exibir('cozinha')

    # Login

    def login(self):
        session_id = self.__model.autenticar(request.forms.getunicode('username', ''),
                                             request.forms.getunicode('senha', ''))
        if not session_id:
            redirect('/portal?erro=1')
        response.set_cookie('session_id', session_id, httponly=True, max_age=3600, path='/')
        redirect('/cozinha')

    def logout(self):
        self.__model.encerrar_sessao(request.get_cookie('session_id'))
        response.delete_cookie('session_id', path='/')
        redirect('/')

    # CRUD de produtos

    def salvar_produto(self):
        self.exigir_login()
        repositorio = self.__model.produtos
        formulario = request.forms
        try:
            produto = Produto(int(formulario.get('id') or repositorio.proximo_id()),
                              formulario.getunicode('nome', ''),
                              formulario.getunicode('categoria', ''),
                              formulario.get('preco', ''),
                              formulario.getunicode('descricao', ''))
        except ValueError as erro:
            return self.produtos(erro=str(erro))
        repositorio.salvar(produto)
        redirect('/produtos')

    def excluir_produto(self, id_produto):
        self.exigir_login()
        self.__model.produtos.remover(id_produto)
        redirect('/produtos')

    # CRUD de pedidos

    def fazer_pedido(self):
        repositorio = self.__model.pedidos
        formulario = request.forms
        try:
            produto = self.__model.produtos.buscar(int(formulario.get('produto_id', 0)))
            pedido = Pedido.novo(repositorio.proximo_id(), formulario.getunicode('cliente', ''),
                                 produto, formulario.get('quantidade', ''))
        except ValueError as erro:
            return self.cardapio(erro=str(erro))
        repositorio.salvar(pedido)
        self.notificar()
        redirect('/acompanhar')

    def avancar_pedido(self, id_pedido):
        self.exigir_login()
        pedido = self.__model.pedidos.buscar(id_pedido)
        if pedido:
            pedido.avancar()
            self.__model.pedidos.salvar(pedido)
            self.notificar()
        redirect('/cozinha')

    def excluir_pedido(self, id_pedido):
        self.exigir_login()
        self.__model.pedidos.remover(id_pedido)
        self.notificar()
        redirect('/cozinha')

    # Websocket

    def pedidos_em_dict(self):
        return [pedido.to_dict() for pedido in self.__model.pedidos.listar()]

    def notificar(self):
        self.__sio.emit('pedidos', self.pedidos_em_dict())
