const socket = io();
const listaPreparo = document.getElementById('lista-preparo');
const listaPronto = document.getElementById('lista-pronto');

function item(pedido) {
    return `<li><strong>#${pedido.id}</strong> ${escapar(pedido.cliente)}</li>`;
}

socket.on('pedidos', pedidos => {
    const emPreparo = pedidos.filter(p => p.status === 'Recebido' || p.status === 'Em preparo');
    const prontos = pedidos.filter(p => p.status === 'Pronto');

    listaPreparo.innerHTML = emPreparo.map(item).join('') || '<li class="vazio">Nenhum pedido</li>';
    listaPronto.innerHTML = prontos.map(item).join('') || '<li class="vazio">Nenhum pedido</li>';
});
