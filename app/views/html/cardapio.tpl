% rebase('app/views/html/base', titulo='Cardápio', script='cardapio.js', usuario=usuario)

<h1>Cardápio</h1>
<p class="subtitulo">Escolha um item, informe seu nome e acompanhe o preparo em tempo real.</p>

% if erro:
<p class="alerta">{{erro}}</p>
% end

% for categoria in categorias:
    % itens = [produto for produto in produtos if produto.categoria == categoria]
    % if itens:
    <h2>{{categoria}}</h2>
    <div class="grade">
        % for produto in itens:
        <form class="cartao produto" action="/pedidos" method="post" data-preco="{{produto.preco}}">
            <h3>{{produto.nome}}</h3>
            <p>{{produto.descricao}}</p>
            <strong class="preco">{{produto.preco_formatado}}</strong>
            <input type="hidden" name="produto_id" value="{{produto.id}}">
            <input name="cliente" placeholder="Seu nome" maxlength="40" required>
            <label>Quantidade
                <input type="number" name="quantidade" value="1" min="1" max="20" required>
            </label>
            <button class="botao">Pedir · <span class="total">{{produto.preco_formatado}}</span></button>
        </form>
        % end
    </div>
    % end
% end

% if not produtos:
<p class="vazio">Nenhum produto cadastrado no momento.</p>
% end
