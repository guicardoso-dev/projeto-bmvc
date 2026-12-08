% rebase('app/views/html/base', titulo='Cozinha', script='cozinha.js', socket=True, usuario=usuario)

<h1>Cozinha <span id="contador" class="selo"></span></h1>
<p class="subtitulo">Novos pedidos aparecem automaticamente. Avance cada pedido até a entrega.</p>

<div class="painel quatro">
    <section class="coluna"><h2>Recebido</h2><ul data-status="Recebido"></ul></section>
    <section class="coluna"><h2>Em preparo</h2><ul data-status="Em preparo"></ul></section>
    <section class="coluna pronto"><h2>Pronto</h2><ul data-status="Pronto"></ul></section>
    <section class="coluna entregue"><h2>Entregue</h2><ul data-status="Entregue"></ul></section>
</div>
