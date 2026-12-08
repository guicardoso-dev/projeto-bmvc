function escapar(texto) {
    const div = document.createElement('div');
    div.textContent = texto;
    return div.innerHTML;
}

function moeda(valor) {
    return valor.toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' });
}

document.querySelectorAll('.topo nav a').forEach(link => {
    if (link.getAttribute('href') === location.pathname) {
        link.classList.add('ativo');
    }
});

document.addEventListener('submit', evento => {
    if (evento.target.matches('form.confirmar') && !confirm('Tem certeza que deseja excluir?')) {
        evento.preventDefault();
    }
});

setTimeout(() => {
    document.querySelectorAll('.alerta').forEach(alerta => alerta.classList.add('sumir'));
}, 5000);
