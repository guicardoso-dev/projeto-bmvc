% rebase('app/views/html/base', titulo='Acompanhar pedidos', script='painel.js', socket=True, usuario=usuario)

<h1>Painel de pedidos</h1>
<p class="subtitulo">Esta tela atualiza sozinha. Quando seu nome aparecer em "Pronto", é só retirar no balcão.</p>

<div class="painel">
    <section class="coluna">
        <h2>Em preparo</h2>
        <ul id="lista-preparo"></ul>
    </section>
    <section class="coluna pronto">
        <h2>Pronto para retirada</h2>
        <ul id="lista-pronto"></ul>
    </section>
</div>
