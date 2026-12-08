% rebase('app/views/html/base', titulo='Área restrita', script=None, usuario=usuario)

<form class="cartao formulario login" action="/portal" method="post">
    <h1>Área restrita</h1>
    <p class="subtitulo">Acesso exclusivo para a equipe da lanchonete.</p>
    % if erro:
    <p class="alerta">Usuário ou senha inválidos.</p>
    % end
    <label>Usuário
        <input name="username" required autofocus>
    </label>
    <label>Senha
        <input name="senha" type="password" required>
    </label>
    <button class="botao">Entrar</button>
</form>
