const socket = io();
const contador = document.getElementById('contador');
const idsConhecidos = new Set();
let primeiraCarga = true;

function cartao(pedido) {
    const novo = !primeiraCarga && !idsConhecidos.has(pedido.id) ? 'novo' : '';
    const avancar = pedido.status !== 'Entregue'
        ? `<form action="/pedidos/${pedido.id}/avancar" method="post"><button class="botao pequeno">Avançar</button></form>`
        : '';

    return `
        <li class="pedido ${novo}">
            <div class="topo-pedido"><strong>#${pedido.id}</strong><span>${pedido.horario}</span></div>
            <p>${escapar(pedido.cliente)}</p>
            <p>${pedido.quantidade}x ${escapar(pedido.produto)}</p>
            <p class="preco">${moeda(pedido.preco_unitario * pedido.quantidade)}</p>
            <div class="acoes">
                ${avancar}
                <form action="/pedidos/${pedido.id}/excluir" method="post" class="confirmar">
                    <button class="botao pequeno perigo">Excluir</button>
                </form>
            </div>
        </li>`;
}

socket.on('pedidos', pedidos => {
    document.querySelectorAll('ul[data-status]').forEach(lista => {
        const daEtapa = pedidos.filter(p => p.status === lista.dataset.status);
        lista.innerHTML = daEtapa.map(cartao).join('') || '<li class="vazio">Vazio</li>';
    });

    pedidos.forEach(p => idsConhecidos.add(p.id));
    primeiraCarga = false;

    const abertos = pedidos.filter(p => p.status !== 'Entregue').length;
    contador.textContent = `${abertos} em aberto`;
    document.title = `(${abertos}) Cozinha | Cantinho do Lanche`;
});
