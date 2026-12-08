document.querySelectorAll('form.produto').forEach(formulario => {
    const preco = parseFloat(formulario.dataset.preco);
    const quantidade = formulario.querySelector('input[name="quantidade"]');
    const total = formulario.querySelector('.total');

    quantidade.addEventListener('input', () => {
        total.textContent = moeda(preco * (parseInt(quantidade.value) || 0));
    });
});
