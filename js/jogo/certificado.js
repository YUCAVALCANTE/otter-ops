// Otter.ops: certificado do curso (todas as missões jogáveis), com código de validação e QR pela base comum do hub
// (docs/certificados.md da Code Fauna: sigla OTR, emissão só para quem entrou e concluiu, conferida no banco).
// Sem conta, o certificado aparece sem código, com o aviso de que só o emitido pela conta é validável.
import { t, L, getLang } from './i18n.js';
import { h, anunciar, limpar, rodape } from './ui.js';
import * as E from './estado.js';
import { usuario, nomeUsuario, abrirConta, emitirCertificado, carregarAjudanteCert } from './conta.js';
import { calcularConquistas, selo } from './conquistas.js';

// O curso fecha com todas as missões e, se o conteúdo tiver projeto final, com ele aprovado (missoes['projeto-final'])
export const cursoCompleto = C => C.ordem.every(id => E.estado().missoes[id]?.concluida) && (!C.projeto || !!E.estado().missoes[C.projeto.id]?.concluida);
const dataLonga = ms => new Intl.DateTimeFormat(getLang() === 'en' ? 'en-GB' : 'pt-BR', { day: 'numeric', month: 'long', year: 'numeric' }).format(new Date(ms));

const MOTIVOS = {
  precisa_entrar: () => L('Entre com a sua conta Code Fauna para emitir o certificado com código de validação.', 'Sign in with your Code Fauna account to issue the certificate with a verification code.'),
  curso_incompleto: e => { const n = Math.max(1, (e.minimo || 0) - (e.feitos || 0)); return L(`A conta ainda mostra ${n} ${n === 1 ? 'missão' : 'missões'} por concluir. Se você acabou de terminar, espere alguns segundos e tente de novo.`, `Your account still shows ${n} ${n === 1 ? 'mission' : 'missions'} left. If you just finished, wait a few seconds and try again.`); },
  nome_invalido: () => L('O nome precisa ter de 2 a 80 caracteres.', 'The name must be 2 to 80 characters long.'),
  rede: () => L('Não deu para emitir agora. Tente de novo em instantes.', 'Could not issue it right now. Try again in a moment.'),
};

export function telaCertificado(C, raiz) {
  const st = E.estado();
  const total = C.ordem.length;
  const feitas = C.ordem.filter(id => st.missoes[id]?.concluida).length;
  const voltar = h('a', { class: 'voltar', href: '#/' }, '‹ ', t('voltarEstante'));
  const titulo = L('Certificado', 'Certificate');

  const projetoFalta = C.projeto && !st.missoes[C.projeto.id]?.concluida;
  const bloqueado = falta => h('figure', { class: 'cert-bloqueado', 'aria-hidden': 'true' },
    h('div', { class: 'cb-papel' }, h('img', { class: 'cb-fundo', src: 'img/certificado-papel.webp', alt: '', width: 1400, height: 990 }),
      h('span', { class: 'cb-linhas' }, h('i'), h('i'), h('i')),
      h('span', { class: 'cb-selo' }, h('img', { src: 'img/selo-cera.webp', alt: '', width: 240, height: 240 }), h('b', {}, falta))),
    h('img', { class: 'cb-iara', src: 'img/iara-corpo.webp', alt: '', width: 420, height: 307 }));
  if (feitas === total && projetoFalta) {
    limpar(raiz).append(h('article', { class: 'pagina-cert envelope' }, voltar,
      h('h1', { tabindex: '-1' }, titulo),
      bloqueado(L('falta o projeto final', 'final project left')),
      h('p', { class: 'lead' }, L(`Você concluiu as ${total} missões. Falta o projeto final, aprovado com ${C.projeto.minimo} de 100 pontos. No fim, a Mestra Iara confere e carimba.`, `You've completed all ${total} missions. The final project is left, passed with ${C.projeto.minimo} out of 100 points. At the end, Captain Iara checks it and stamps it.`)),
      h('div', { class: 'acoes esq' }, h('a', { class: 'btn ouro', href: '#/projeto' }, L('Fazer o projeto final', 'Do the final project')))));
    return;
  }
  if (feitas < total) {
    limpar(raiz).append(h('article', { class: 'pagina-cert envelope' }, voltar,
      h('h1', { tabindex: '-1' }, titulo),
      bloqueado(L(`falta${total - feitas > 1 ? 'm' : ''} ${total - feitas} ${total - feitas > 1 ? 'missões' : 'missão'}`, `${total - feitas} mission${total - feitas > 1 ? 's' : ''} left`)),
      h('p', { class: 'lead' }, L(`Você concluiu ${feitas} de ${total} missões. O certificado sai quando as ${total} estiverem concluídas${C.projeto ? ' e o projeto final for aprovado' : ''}.`, `You have completed ${feitas} of ${total} missions. The certificate is available once all ${total} are complete${C.projeto ? ' and the final project is passed' : ''}.`)),
      h('p', { class: 'small' }, L('Com a conta Code Fauna, ele vem com um código e um QR code que qualquer pessoa pode conferir.', 'With a Code Fauna account, it comes with a code and a QR code anyone can verify.')),
      h('div', { class: 'acoes esq' }, h('a', { class: 'btn ouro', href: '#/' }, L('Seguir a jornada', 'Continue the journey')))));
    return;
  }

  const quando = Math.max(...[...C.ordem, ...(C.projeto ? [C.projeto.id] : [])].map(id => st.missoes[id].concluidaEm || Date.now()));
  const notaProjeto = C.projeto ? st.missoes[C.projeto.id]?.nota : null;
  const nomeTxt = h('span', { class: 'cert-nome' });
  const nomeAtual = () => (st.ajustes.nome?.trim() || nomeUsuario() || '').slice(0, 80);
  const pintarNome = () => { nomeTxt.textContent = st.certificado?.nome || nomeAtual() || L('(seu nome)', '(your name)'); };
  const campo = h('input', { id: 'cert-nome', type: 'text', maxlength: '80', autocomplete: 'name', value: nomeAtual() });
  campo.addEventListener('input', () => { E.ajustar('nome', campo.value.slice(0, 80)); if (!st.certificado) pintarNome(); });
  const validacao = h('div', { class: 'cert-validacao', hidden: true });
  const status = h('div', { class: 'cert-status', 'aria-live': 'polite' });
  const carga = h('p', { class: 'cert-carga', hidden: true });

  function mostrarCodigo(cert) {
    limpar(validacao);
    const qr = h('div', { class: 'cert-qr' });
    if (cert.qr) {
      const doc = new DOMParser().parseFromString(cert.qr, 'image/svg+xml');
      if (doc.documentElement?.nodeName === 'svg') qr.append(document.importNode(doc.documentElement, true));
    }
    const url = cert.url || `https://yucavalcante.com/code-fauna/validar/?c=${encodeURIComponent(cert.codigo)}`;
    validacao.append(qr, h('div', {},
      h('p', { class: 'cert-codigo-rot' }, L('Código de validação', 'Verification code')),
      h('p', { class: 'cert-codigo' }, cert.codigo),
      h('p', { class: 'cert-verifique' }, L('Confira a autenticidade em', 'Verify at'), ' ', h('a', { href: url }, 'yucavalcante.com/code-fauna/validar/'))));
    validacao.hidden = false;
    pintarNome();
  }

  const emitir = h('button', { class: 'btn ouro', type: 'button', onclick: async () => {
    emitir.disabled = true;
    limpar(status).append(h('p', {}, L('Emitindo…', 'Issuing…')));
    try {
      const cert = await emitirCertificado(campo.value.trim() || nomeAtual());
      st.certificado = { codigo: cert.codigo, nome: cert.nome, url: cert.url, qr: cert.qr, em: cert.emitido_em };
      E.salvar();
      mostrarCodigo(st.certificado);
      const ok = L('Certificado emitido.', 'Certificate issued.');
      limpar(status).append(h('p', { class: 'ok' }, ok));
      anunciar(`${ok} ${cert.codigo}`);
    } catch (e) {
      limpar(status).append(h('p', { class: 'erro' }, e.texto || (MOTIVOS[e.motivo] || MOTIVOS.rede)(e)),
        e.motivo === 'precisa_entrar' ? h('button', { class: 'btn couro mini', type: 'button', onclick: () => abrirConta() }, L('Entrar', 'Sign in')) : null);
    } finally { emitir.disabled = false; }
  } }, st.certificado?.codigo ? L('Emitir de novo (o código continua o mesmo)', 'Issue again (same code)') : L('Emitir com código', 'Issue with code'));

  // o nome vem primeiro e sozinho: o que se digita aparece no papel na hora; a conta é um convite à parte, depois do certificado
  const blocoNome = h('section', { class: 'cartao cert-nome-bloco' },
    h('p', { class: 'cert-campo' }, h('label', { for: 'cert-nome' }, L('Seu nome aparece assim', 'Your name appears like this')), campo,
      h('small', {}, L('O certificado logo abaixo muda enquanto você digita.', 'The certificate below changes as you type.'))));
  const blocoEmitir = usuario()
    ? h('section', { class: 'cartao cert-emitir' },
        h('h2', {}, L('Certificado com código de validação', 'Certificate with verification code')),
        h('p', {}, L(`O banco confere no progresso salvo na sua conta se as ${total} missões${C.projeto ? ' e o projeto final' : ''} foram concluídos e gera um código único, com QR code. Sai com o nome escrito acima; emitir de novo corrige o nome até 2 vezes, nos 7 dias depois da emissão, e mantém o código.`, `The database checks the progress saved in your account for all ${total} missions${C.projeto ? ' and the final project' : ''} and generates a unique code, with a QR code. It uses the name typed above; issuing again fixes the name up to 2 times, within 7 days of issue, and keeps the code.`)),
        h('div', { class: 'acoes esq' }, emitir), status)
    : h('section', { class: 'cartao cert-emitir cert-convite' },
        h('h2', {}, L('Quer um código de validação?', 'Want a verification code?')),
        h('p', {}, L('Entre na sua conta Code Fauna e o certificado ganha um código e um QR code que qualquer pessoa pode conferir. É opcional: sem conta, ele pode ser impresso do mesmo jeito, só não tem código.', 'Sign in to your Code Fauna account and the certificate gets a code and a QR code anyone can verify. It is optional: without an account it can be printed just the same, only without a code.')),
        h('div', { class: 'acoes esq' }, h('button', { class: 'btn couro', type: 'button', onclick: () => abrirConta() }, L('Entrar na conta Code Fauna', 'Sign in to Code Fauna'))));

  const conquistas = calcularConquistas(C, st).filter(c => c.ganha);
  // a tripulação que acompanhou a jornada assina embaixo: os três medalhões no alto e a assinatura da Mestra Iara no pé
  const medalhoes = h('p', { class: 'cert-tripulacao', 'aria-hidden': 'true' }, ['otter', 'davi', 'iara'].map(q => h('img', { src: `img/retrato-${q}.webp`, alt: '', width: 256, height: 256 })));
  const assinatura = h('div', { class: 'cert-assina' }, h('img', { src: 'img/assinatura-iara.webp', alt: '', width: 360, height: 184 }),
    h('p', {}, h('b', {}, L('Mestra Iara', 'Captain Iara')), h('span', {}, L('Capitã do porto, representa a Prefeitura de Luma, patrocinadora do projeto', 'Harbour master, representing Luma City Hall, the project\'s sponsor'))));
  const certificado = h('section', { class: 'certificado', 'aria-labelledby': 'cert-h' },
    medalhoes,
    h('p', { class: 'cert-marca' }, 'Code Fauna · Otter.ops'),
    h('h2', { id: 'cert-h' }, L('Certificado de conclusão', 'Certificate of completion')),
    h('p', { class: 'cert-texto' }, L('Certificamos que', 'This certifies that'), ' ', nomeTxt, ' ',
      L(`concluiu as ${total} missões dos ${C.mundos.length} mundos de Otter.ops · Gestão de projetos e processos, com o projeto final “${C.projeto ? C.projeto.titulo.pt : ''}”${notaProjeto ? ` (${notaProjeto} de 100 pontos)` : ''}.`,
        `completed all ${total} missions across the ${C.mundos.length} worlds of Otter.ops · Project and process management, with the final project “${C.projeto ? C.projeto.titulo.en : ''}”${notaProjeto ? ` (${notaProjeto} out of 100 points)` : ''}.`)),
    h('p', { class: 'cert-temas' }, L('Escopo e entregáveis · EAP e estimativas · caminho crítico · capacidade e alocação · riscos · Scrum e Kanban · BPMN e fluxo de valor · Lean · variação e melhoria · gargalos · partes interessadas e mudança · indicadores e retrospectiva', 'Scope and deliverables · WBS and estimates · critical path · capacity and allocation · risk · Scrum and Kanban · BPMN and value stream · Lean · variation and improvement · bottlenecks · stakeholders and change · indicators and retrospective')),
    carga,
    h('p', { class: 'cert-data' }, dataLonga(quando)),
    validacao,
    assinatura,
    h('img', { class: 'cert-selo-cera', src: 'img/selo-cera.webp', alt: L('Selo de cera da Code Fauna', 'Code Fauna wax seal'), width: 240, height: 240 }));

  pintarNome();
  if (st.certificado?.codigo) mostrarCodigo(st.certificado);
  // carga horária: a mesma tabela de todos os jogos, no ajudante do hub (só aparece se ele responder)
  carregarAjudanteCert().then(CF => {
    const hrs = CF?.cargaHoraria?.('ops');
    if (hrs) { carga.textContent = L(`Carga horária: ${hrs} h`, `Workload: ${hrs} h`); carga.hidden = false; }
  }).catch(() => {});

  limpar(raiz).append(h('article', { class: 'pagina-cert envelope' }, voltar,
    h('h1', { tabindex: '-1' }, titulo),
    blocoNome, certificado,
    h('p', { class: 'cert-nota' }, L('Otter.ops é um jogo gratuito e de código aberto da Code Fauna. Este certificado registra a conclusão das atividades; não é um diploma nem acreditação profissional.', 'Otter.ops is a free, open-source Code Fauna game. This certificate records completion of the activities; it is not a diploma or professional accreditation.')),
    blocoEmitir,
    conquistas.length ? h('div', { class: 'cert-selos' }, h('p', { class: 'kicker' }, L('Selos da caderneta', 'Notebook stamps')), conquistas.map(c => h('span', { class: 'cert-selo' }, selo(c, true), h('small', {}, L(c.nome.pt, c.nome.en))))) : null,
    h('div', { class: 'acoes esq' }, h('button', { class: 'btn couro', type: 'button', onclick: () => print() }, L('Imprimir ou salvar em PDF', 'Print or save as PDF')))), rodape());
}
