const statusLoja = document.getElementById('status-loja');
const hora = new Date().getHours();
const aberto = hora >= 10 && hora < 22;

statusLoja.textContent = aberto ? '● Aberto agora' : '● Fechado agora';
statusLoja.classList.add(aberto ? 'aberto' : 'fechado');
