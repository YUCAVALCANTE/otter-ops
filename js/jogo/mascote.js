// Otter.ops: a Otter viva, lontra de papel recortado. Três poses do mesmo desenho (corpo, feliz e pensa) empilhadas;
// o CSS troca a pose com um esmaecido curto e faz a respiração e a mexerica balançar. Com "reduzir movimento" só troca a pose.
// feliz: cabeça erguida, olhos fechados de contente. pensa: cabeça inclinada (passa sozinha).
// murcha (erro): volta para a pose pensativa, sem festa e sem bronca.
import { h } from './ui.js';
import { L } from './i18n.js';

const ESTADOS = ['feliz', 'pensa', 'murcha'];

export function capyVivo({ classe = '' } = {}) {
  const pose = n => h('img', { class: `cp-${n}`, src: `img/otter-${n}.webp`, alt: '', width: 560, height: 470, decoding: 'async' });
  // a pose "pisca" é o corpo com o olho fechado: o CSS mostra por um instante, de tempos em tempos; a base de papelão fica por baixo
  const el = h('div', { class: `capy-vivo ${classe}`, 'aria-hidden': 'true' }, h('span', { class: 'cp-base' }, h('b', {}, L('COORDENAÇÃO', 'COORDINATION'))), h('div', { class: 'cp-respira' }, ['corpo', 'pisca', 'feliz', 'pensa'].map(pose)));
  let tempo = null, vez = 0;
  // só aparece quando as três poses carregaram: nunca um quadro vazio no meio da troca
  el.classList.add('cp-esperando');
  Promise.all([...el.querySelectorAll('img')].map(i => (i.decode ? i.decode() : Promise.resolve()).catch(() => {}))).then(() => el.classList.remove('cp-esperando'));
  return {
    el,
    reagir(tipo) {
      const minha = ++vez;
      el.classList.remove(...ESTADOS);
      if (!tipo || minha !== vez) return;
      el.classList.add(tipo);
      clearTimeout(tempo);
      // a alegria fica até a próxima resposta; o "pensando" e o erro passam sozinhos
      if (tipo !== 'feliz') tempo = setTimeout(() => el.classList.remove(tipo), 2400);
    },
  };
}

// Base da Capybara nas telas de foco sem a lógica da missão (diagnóstico, revisão, projeto). No celular e no tablet ela
// senta na barra de botões, só a cabeça: o balão fica recolhido com um sinal de recado e abre ao tocar, para nunca cobrir
// os botões. O balão é role="status", então o leitor de tela ouve a fala mesmo recolhida.
// a Jaci conduz o projeto final: tamanduá pintada, de pé no palco; feliz quando aprova
export function iaraViva() {
  const el = h('div', { class: 'jaci-viva', 'aria-hidden': 'true' },
    h('img', { class: 'jv-corpo', src: 'img/iara-corpo.webp', alt: '', width: 420, height: 405 }),
    h('img', { class: 'jv-feliz', src: 'img/iara-feliz.webp', alt: '', width: 420, height: 405 }));
  return { el, reagir(tipo) { el.classList.toggle('feliz', tipo === 'feliz'); } };
}

export function baseGuia(balao, vivo, quem = 'otter') {
  const jaci = quem === 'iara';
  const cabeca = h('button', { type: 'button', class: 'capy-cabeca', 'aria-label': jaci ? L('Ouvir a Mestra Iara', 'Hear Captain Iara') : L('Ouvir a Otter', 'Hear Otter') }, h('img', { src: jaci ? 'img/retrato-iara.webp' : 'img/retrato-otter.webp', alt: '', width: '256', height: '256' }));
  const base = h('div', { class: 'lado-base' }, balao, vivo.el, cabeca);
  const empilhado = matchMedia('(max-width: 1020px)');
  const recolher = () => { if (empilhado.matches && balao.textContent.trim()) base.classList.add('recolhido', 'tem-recado'); };
  cabeca.addEventListener('click', () => { base.classList.remove('tem-recado'); base.classList.toggle('recolhido'); });
  new MutationObserver(recolher).observe(balao, { childList: true });
  return base;
}
