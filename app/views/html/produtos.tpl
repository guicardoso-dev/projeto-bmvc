% rebase('app/views/html/base', titulo='Produtos', script=None, usuario=usuario)

<h1>Gerenciar produtos</h1>
<p class="subtitulo">Cadastre, edite e exclua os itens do cardápio.</p>

% if erro:
<p class="alerta">{{erro}}</p>
% end

<div class="duas-colunas">
    <form class="cartao formulario" action="/produtos" method="post">
        <h2>{{'Editar produto' if editando else 'Novo produto'}}</h2>
        % if editando:
        <input type="hidden" name="id" value="{{editando.id}}">
        % end
        <label>Nome
            <input name="nome" value="{{editando.nome if editando else ''}}" required>
        </label>
        <label>Categoria
            <select name="categoria">
                % for categoria in categorias:
                <option {{'selected' if editando and editando.categoria == categoria else ''}}>{{categoria}}</option>
                % end
            </select>
        </label>
        <label>Preço (R$)
            <input name="preco" value="{{'%.2f' % editando.preco if editando else ''}}" placeholder="Ex.: 18,90" required>
        </label>
        <label>Descrição
            <textarea name="descricao" rows="3">{{editando.descricao if editando else ''}}</textarea>
        </label>
        <button class="botao">Salvar</button>
        % if editando:
        <a href="/produtos" class="cancelar">Cancelar edição</a>
        % end
    </form>

    <table class="cartao tabela">
        <thead>
            <tr><th>Produto</th><th>Categoria</th><th>Preço</th><th>Ações</th></tr>
        </thead>
        <tbody>
            % for produto in produtos:
            <tr>
                <td>{{produto.nome}}</td>
                <td>{{produto.categoria}}</td>
                <td>{{produto.preco_formatado}}</td>
                <td class="acoes">
                    <a href="/produtos/editar/{{produto.id}}" class="botao pequeno">Editar</a>
                    <form action="/produtos/{{produto.id}}/excluir" method="post" class="confirmar">
                        <button class="botao pequeno perigo">Excluir</button>
                    </form>
                </td>
            </tr>
            % end
        </tbody>
    </table>
</div>
