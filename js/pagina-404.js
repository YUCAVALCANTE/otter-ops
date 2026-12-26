// Otter.ops: a página 404 mostra só o idioma escolhido (o mesmo do jogo e da Code Fauna)
(() => {
  let l = null;
  try { l = localStorage.getItem('code-fauna-idioma'); } catch { /* sem armazenamento */ }
  if (l !== 'pt' && l !== 'en') l = (navigator.language || 'pt').toLowerCase().startsWith('pt') ? 'pt' : 'en';
  document.documentElement.lang = l === 'pt' ? 'pt-BR' : 'en';
  if (l === 'en') document.title = 'Page not found · Otter.ops';
  document.querySelectorAll('[data-l]').forEach(el => { el.hidden = el.dataset.l !== l; });
})();
