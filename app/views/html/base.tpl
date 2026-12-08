<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{titulo}} | Cantinho do Lanche</title>
    <link rel="stylesheet" type="text/css" href="/static/css/style.css">
    % if get('socket', False):
    <script src="https://cdn.socket.io/4.7.5/socket.io.min.js"></script>
    % end
    <script src="/static/js/main.js" defer></script>
    % if get('script'):
    <script src="/static/js/{{script}}" defer></script>
    % end
</head>
<body>
    % include('app/views/html/menu')
    <main class="container">
        {{!base}}
    </main>
    <footer class="rodape">Cantinho do Lanche · Projeto BMVC de Orientação a Objetos</footer>
</body>
</html>
