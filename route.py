import eventlet
eventlet.monkey_patch()

from eventlet import wsgi
import socketio
from bottle import Bottle, static_file
from app.controllers.application import Application


app = Bottle()
sio = socketio.Server(async_mode='eventlet')
ctl = Application(sio)


#-----------------------------------------------------------------------------
# Rotas:

@app.route('/static/<filepath:path>')
def serve_static(filepath):
    return static_file(filepath, root='./app/static')


#-----------------------------------------------------------------------------
# Páginas públicas:

@app.route('/', method='GET')
def inicio():
    return ctl.render('inicio')

@app.route('/cardapio', method='GET')
def cardapio():
    return ctl.render('cardapio')

@app.route('/acompanhar', method='GET')
def acompanhar():
    return ctl.render('acompanhar')

@app.route('/pedidos', method='POST')
def fazer_pedido():
    return ctl.fazer_pedido()


#-----------------------------------------------------------------------------
# Login:

@app.route('/portal', method='GET')
def portal():
    return ctl.render('portal')

@app.route('/portal', method='POST')
def login():
    return ctl.login()

@app.route('/logout', method='POST')
def logout():
    return ctl.logout()


#-----------------------------------------------------------------------------
# Área restrita:

@app.route('/produtos', method='GET')
@app.route('/produtos/editar/<id_produto:int>', method='GET')
def produtos(id_produto=None):
    return ctl.render('produtos', id_produto)

@app.route('/produtos', method='POST')
def salvar_produto():
    return ctl.salvar_produto()

@app.route('/produtos/<id_produto:int>/excluir', method='POST')
def excluir_produto(id_produto):
    return ctl.excluir_produto(id_produto)

@app.route('/cozinha', method='GET')
def cozinha():
    return ctl.render('cozinha')

@app.route('/pedidos/<id_pedido:int>/avancar', method='POST')
def avancar_pedido(id_pedido):
    return ctl.avancar_pedido(id_pedido)

@app.route('/pedidos/<id_pedido:int>/excluir', method='POST')
def excluir_pedido(id_pedido):
    return ctl.excluir_pedido(id_pedido)


#-----------------------------------------------------------------------------
# Websocket:

@sio.event
def connect(sid, environ):
    sio.emit('pedidos', ctl.pedidos_em_dict(), to=sid)


#-----------------------------------------------------------------------------


if __name__ == '__main__':

    print('Servidor rodando em http://localhost:8080')
    wsgi.server(eventlet.listen(('0.0.0.0', 8080)), socketio.WSGIApp(sio, app))
