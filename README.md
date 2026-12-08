# Cantinho do Lanche — Painel de Pedidos (BMVC)

Aplicação web feita com o framework **BMVC** (Bottle) para a disciplina de Orientação a Objetos.
O cliente faz pedidos pelo cardápio, a cozinha gerencia os pedidos em uma área restrita e o painel público mostra o andamento em tempo real via WebSocket.

## Vídeo de apresentação

🎥 [Link do vídeo no YouTube](https://youtu.be/_aw5-H10rYk)

## Como executar

Requisito: Python 3.10 a 3.12 (recomendado 3.12).

```bash
pip install -r requirements.txt
python route.py
```

Acesse **http://localhost:8080** no navegador.

Login da área restrita: usuário `admin`, senha `admin123`.

## Funcionalidades

| Nível | O que foi feito |
|-------|-----------------|
| BMVC I | Página inicial (`/`) com CSS e JS (status "aberto/fechado" calculado pelo horário). |
| BMVC II | CRUD de **Produtos** (`/produtos`) e de **Pedidos** (criar no `/cardapio`, listar, avançar etapa e excluir na `/cozinha`). |
| BMVC III | Login (`/portal`) com `session_id` em cookie. `/produtos` e `/cozinha` só abrem com usuário autenticado. |
| BMVC IV | WebSocket (Socket.IO): novos pedidos e mudanças de etapa aparecem na hora em `/cozinha` e `/acompanhar`, sem recarregar a página. |

## Estrutura

```
route.py                      rotas e servidor (Bottle + Socket.IO)
app/
├── controllers/
│   ├── application.py        controlador principal (páginas e ações)
│   ├── datarecord.py         banco de dados da aplicação e sessões de login
│   ├── repositorio.py        persistência genérica em JSON
│   └── db/                   arquivos JSON (produtos, pedidos, usuários)
├── models/
│   ├── entidade.py           classe abstrata base
│   ├── produto.py
│   ├── pedido.py
│   └── usuario.py
├── static/                   css e js
└── views/html/               templates .tpl
```

