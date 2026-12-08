<header class="topo">
    <a href="/" class="logo">🍔 Cantinho do Lanche</a>
    <nav>
        <a href="/">Início</a>
        <a href="/cardapio">Cardápio</a>
        <a href="/acompanhar">Acompanhar pedidos</a>
        % if usuario:
        <a href="/cozinha">Cozinha</a>
        <a href="/produtos">Produtos</a>
        <form action="/logout" method="post">
            <button class="botao-link">Sair ({{usuario.username}})</button>
        </form>
        % else:
        <a href="/portal" class="destaque">Área restrita</a>
        % end
    </nav>
</header>
