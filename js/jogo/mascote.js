// Otter.ops: a Otter viva, lontra de papel recortado. Seis poses do mesmo bicho (corpo, pisca, aponta, feliz, pensa, preocupa) empilhadas;
// o CSS troca a pose com um esmaecido curto e faz a respiração e a mexerica balançar. Com "reduzir movimento" só troca a pose.
// feliz: cabeça erguida, olhos fechados de contente. pensa: cabeça inclinada (passa sozinha).
// murcha (erro): fica preocupada, sem festa e sem bronca.
import { h } from './ui.js';
import { L } from './i18n.js';

const ESTADOS = ['feliz', 'pensa', 'murcha', 'aponta'];

export function capyVivo({ classe = '' } = {}) {
  const pose = n => h('img', { class: `cp-${n}`, src: `img/otter-${n}.webp`, alt: '', width: 560, height: 285, decoding: 'async' });
  // a pose "pisca" é o corpo com o olho fechado: o CSS mostra por um instante, de tempos em tempos.
  // aponta: mostra a pergunta; feliz: de pé, braços para cima; pensa: sentada, pata no queixo; murcha (erro): preocupada, encolhida
  // cp-chao: o pedaço de cais de papelão onde ela pisa (nenhuma pose flutua no vazio)
  const el = h('div', { class: `capy-vivo ${classe}`, 'aria-hidden': 'true' }, h('span', { class: 'cp-chao' }), h('div', { class: 'cp-respira' }, ['corpo', 'pisca', 'feliz', 'pensa', 'aponta', 'preocupa'].map(pose)));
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
      if (tipo !== 'feliz' && tipo !== 'aponta') tempo = setTimeout(() => el.classList.remove(tipo), 2400);
    },
  };
}

// Base da Otter nas telas de foco sem a lógica da missão (diagnóstico, revisão, projeto). No celular e no tablet ela
// senta na barra de botões, só a cabeça: o balão fica recolhido com um sinal de recado e abre ao tocar, para nunca cobrir
// os botões. O balão é role="status", então o leitor de tela ouve a fala mesmo recolhida.
// a Mestra Iara conduz o projeto final: pelicano recortado, de pé no palco; feliz quando aprova
export function iaraViva() {
  const el = h('div', { class: 'iara-viva', 'aria-hidden': 'true' }, h('span', { class: 'cp-chao' }),
    h('img', { class: 'jv-corpo', src: 'img/iara-corpo.webp', alt: '', width: 420, height: 307 }),
    h('img', { class: 'jv-feliz', src: 'img/iara-feliz.webp', alt: '', width: 420, height: 307 }));
  return { el, reagir(tipo) { el.classList.toggle('feliz', tipo === 'feliz'); } };
}

export function baseGuia(balao, vivo, quem = 'otter') {
  const iara = quem === 'iara';
  // no celular só o medalhão aparece: a reação da Otter (feliz no acerto, preocupada no erro) troca o retrato dentro dele
  const reacoes = iara ? [] : ['feliz', 'preocupa'].map(r => h('img', { class: `oc-${r}`, src: `img/retrato-otter-${r}.webp`, alt: '', width: '256', height: '256' }));
  const cabeca = h('button', { type: 'button', class: 'otter-cabeca', 'aria-label': iara ? L('Ouvir a Mestra Iara', 'Hear Captain Iara') : L('Ouvir a Otter', 'Hear Otter') }, h('img', { class: 'oc-base', src: iara ? 'img/retrato-iara.webp' : 'img/retrato-otter.webp', alt: '', width: '256', height: '256' }), ...reacoes);
  const base = h('div', { class: 'lado-base' }, balao, vivo.el, cabeca);
  const empilhado = matchMedia('(max-width: 1020px)');
  const recolher = () => { if (empilhado.matches && balao.textContent.trim()) base.classList.add('recolhido', 'tem-recado'); };
  cabeca.addEventListener('click', () => { base.classList.remove('tem-recado'); base.classList.toggle('recolhido'); });
  new MutationObserver(recolher).observe(balao, { childList: true });
  return base;
}
