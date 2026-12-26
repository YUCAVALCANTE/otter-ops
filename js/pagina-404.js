// Otter.ops: a página 404 mostra só um idioma: o escolhido no jogo (o mesmo da Code Fauna) ou o ?lang= do endereço.
// Sem escolha guardada, fica em português, a língua principal do site (antes caía no inglês do navegador).
(() => {
  let l = new URLSearchParams(location.search).get('lang');
  if (l !== 'pt' && l !== 'en') { try { l = localStorage.getItem('code-fauna-idioma'); } catch { /* sem armazenamento */ } }
  if (l !== 'pt' && l !== 'en') l = 'pt';
  document.documentElement.lang = l === 'pt' ? 'pt-BR' : 'en';
  document.title = l === 'en' ? 'Page not found · Otter.ops' : 'Página não encontrada · Otter.ops';
  document.querySelectorAll('[data-l]').forEach(el => { el.hidden = el.dataset.l !== l; });
})();
