// Otter.ops: textos fixos da interface em PT e EN. tx() lê os textos {pt, en} do conteúdo.
const CHAVE_IDIOMA = 'code-fauna-idioma';
let lang = 'pt';
export const getLang = () => lang;
export function setLang(l, guardar = false) {
  lang = l === 'en' ? 'en' : 'pt';
  document.documentElement.lang = lang === 'en' ? 'en' : 'pt-BR';
  if (guardar) { try { localStorage.setItem(CHAVE_IDIOMA, lang); } catch { /* sem armazenamento */ } }
}
// Idioma: ?lang= na URL, depois o escolhido em qualquer jogo da Code Fauna, depois o do navegador.
export function idiomaInicial() {
  const q = new URLSearchParams(location.search).get('lang');
  if (q === 'en' || q === 'pt') return q;
  try { const g = localStorage.getItem(CHAVE_IDIOMA); if (g === 'en' || g === 'pt') return g; } catch { /* nada */ }
  return /^pt/i.test(navigator.language || 'pt') ? 'pt' : 'en';
}
export const tx = o => o == null ? '' : typeof o === 'string' ? o : (o[lang] ?? o.pt ?? '');
export const L = (pt, en) => lang === 'en' ? en : pt;
// Dicas e metas dos laboratórios no celular/tablet (pointer: coarse): "toque" no lugar de "clique" e sem o caminho
// pelo teclado (Enter, Tab, setas), que lá não existe. Os textos que ensinam mouse e teclado (lições) não passam por aqui.
const TROCAS_TOQUE = [
  [/\s*Se preferir o teclado:[^.]*\./g, ''], [/\s*If you prefer the keyboard:[^.]*\./g, ''],
  [/\s*\((?:ou )?Tab até [^)]*\)/g, ''], [/\s*\(Tab to [^)]*\)/g, ''],
  [/\s*\(ou (?:escolher e apertar )?Enter\)/g, ''], [/\s*\(or (?:choose it and press )?Enter\)/g, ''],
  [/e aperte Enter/g, 'e toque em ✓'], [/and press Enter/g, 'and tap ✓'],
  [/clique com o botão direito/g, 'toque e segure'], [/Clique com o botão direito/g, 'Toque e segure'],
  [/[Rr]ight-click(?:ing)?/g, m => (m[0] === 'R' ? 'Long-press' : 'long-press') + (m.endsWith('ing') ? 'ing' : '')],
  [/duplo clique/g, 'toque duplo'], [/Duplo clique/g, 'Toque duplo'], [/double-click/g, 'double-tap'], [/Double-click/g, 'Double-tap'],
  [/\bClique\b/g, 'Toque'], [/\bclique\b/g, 'toque'], [/\bclicar\b/g, 'tocar'], [/\bClicar\b/g, 'Tocar'],
  [/\bClick\b/g, 'Tap'], [/\bclick\b/g, 'tap'], [/\bclicking\b/g, 'tapping'],
];
export const ehToque = () => typeof matchMedia === 'function' && matchMedia('(pointer: coarse)').matches;
export const praToque = o => { if (!ehToque() || o == null) return o; let s = tx(o); for (const [a, b] of TROCAS_TOQUE) s = s.replace(a, b); return s; };

const T = {
  pt: {
    titulo: 'Gestão de projetos e processos, jogando · Otter.ops',
    voltarCf: 'Voltar para a Code Fauna', ajustes: 'Ajustes', fechar: 'Fechar', idioma: 'Idioma', inicio: 'Início',
    lead: 'O porto de Luma vai ganhar um cais novo e precisa de alguém que coordene: escopo, cronograma, riscos, filas e gargalos. Com a lontra Otter, você decide em casos realistas de um porto inventado, onde errar não afunda nenhum navio, um passo de cada vez.',
    comecar: 'Começar a jornada', continuar: 'Continuar', continuarMissao: 'Continuar: {m}', proximaMissao: 'Próxima missão:', primeiraVez: 'A primeira missão leva um minuto.',
    xp: 'XP', nivel: 'Nível', sequencia: 'Dias seguidos', meta: 'Meta da semana', metaDias: '{a} de {b} dias', semMeta: 'Definir meta',
    slogan: 'Planeje. Melhore. Entregue.', estante: 'A carta do porto de Luma', estanteTx: 'Cada lugar do porto é um mundo com três missões. São 12 lugares em 4 partes de 3; a última missão de cada parte é um desafio. Termine as três missões e o lugar acende no mapa.', leadCurto: 'Casos realistas, num porto inventado: planejar, priorizar e destravar o fluxo, sem medo de errar.', estanteCurto: 'Cada lugar é um mundo com três missões. Siga a rota de barbante.',
    ato: 'Parte {n}', mundo: 'Mundo {n}', missoesDe: '{a} de {b} missões', travado: 'Conclua o mundo {n} para abrir', aberto: 'Aberto', completo: 'Completo',
    gavetas: 'Na prateleira da capitã', revisao: 'Revisão', revisaoTx: '{n} perguntas para hoje', revisaoNada: 'Nada para hoje', diario: 'Caderno de dicas', diarioTx: '{n} dicas anotadas',
    conquistas: 'Selos', conquistasTx: '{a} de {b} selos', certificado: 'Certificado', certificadoTx: '{a}/{b} missões + projeto final', jaSei: 'Já sei um pouco', jaSeiTx: 'Teste rápido por parte',
    projeto: 'Projeto final', projetoTx: 'A inauguração do cais',
    sumario: 'Sumário', vaiSaber: 'Ao fim deste mundo você sabe', desafioAto: 'Desafio da parte', nova: 'Nova', emAndamento: 'Em andamento', concluida: 'Concluída', pulada: 'Liberada pelo teste',
    jogar: 'Jogar', jogarDeNovo: 'Jogar de novo', retomar: 'Retomar', voltarEstante: 'Voltar ao mapa',
    passo: 'Passo {a} de {b}', verificar: 'Verificar', seguir: 'Seguir', pedirDica: 'Dica', dicaN: 'Dica {a} de {b}', exemplo: 'Ver o raciocínio', comecarMissao: 'Começar a missão',
    certo: 'Isso!', quase: 'Quase', ainda: 'Ainda não', escolhaUma: 'Escolha uma opção antes de verificar.', escolhaAlgo: 'Marque pelo menos uma opção.', classifiqueTodos: 'Escolha um grupo para cada item.', preenchaTudo: 'Preencha todas as células.', digiteNumero: 'Escreva um número, como 12 ou 12,5.', treineAntes: 'Faça no aparelho antes de verificar.', treineDeNovo: 'Faça no aparelho antes de verificar.',
    certeza: 'Antes de verificar: quanta certeza você tem?', certeza1: 'Chute', certeza2: 'Acho que sim', certeza3: 'Tenho certeza',
    calibrou: 'Você tinha certeza e acertou: confiança bem calibrada.', surpresa: 'Você tinha certeza e não era isso. Ótimo: é a surpresa que mais ensina.',
    casoNovo: 'Situação nova', casoNovoTx: 'Agora sem a explicação: use o que a missão mostrou.', regraDiario: 'Para o caderno', ideia: 'A ideia', termos: 'Palavras novas',
    fimTitulo: 'Missão concluída', fimXp: '+{n} XP', fimNivel: 'Marca da missão: {n}', nivel1: 'Feita com o exemplo', nivel2: 'Feita sem ajuda', nivel3: 'Sem ajuda, até no caso novo',
    nivelExp1: 'Você chegou até o fim, e com o exemplo isso também vale. Quando quiser, refaça sem ele e a marca sobe.', nivelExp2: 'Você resolveu as etapas sem ajuda. Para a marca máxima, jogue de novo errando no máximo uma pergunta e acerte também o caso novo sem dica.', nivelExp3: 'Marca máxima: resolveu tudo sem ajuda, até o caso novo.',
    proxima: 'Próxima missão', paraEstante: 'Voltar ao mapa', retomando: 'Você parou aqui da última vez.',
    ordemCima: 'Subir', ordemBaixo: 'Descer', posicao: 'posição {a} de {b}',
    textoMaior: 'Texto maior', contraste: 'Mais contraste', animacoes: 'Animações', sons: 'Sons', metricas: 'Métricas anônimas', metricasTx: 'Ajudam a descobrir onde as pessoas travam. Nada que você digita sai do aparelho.',
    apagar: 'Apagar meu progresso neste aparelho', apagarQ: 'Tem certeza? Clique de novo para apagar.', apagado: 'Progresso apagado.', sim: 'Ligado', nao: 'Desligado', auto: 'Seguir o sistema',
    quemOtter: 'Otter, coordenadora do porto',
    quemDavi: 'Davi, assistente de projetos',
    quemIara: 'Mestra Iara, capitã do porto, representa a Prefeitura de Luma, patrocinadora do projeto',
    rodape: 'Otter.ops faz parte da Code Fauna. Gratuito e de código aberto.', privacidade: 'Privacidade', termosUso: 'Termos de uso', ementa: 'Ementa', codigo: 'Código no GitHub',
    erroCarregar: 'Não deu para abrir o jogo. Tente atualizar a página.', semArmazenamento: 'Este navegador não deixa guardar o progresso. Dá para jogar, mas ele some ao fechar.',
    nivelNome1: 'Lontra no cais', nivelNome2: 'Lontra do armazém', nivelNome3: 'Lontra do guindaste', nivelNome4: 'Lontra do farol', nivelNome5: 'Lontra da doca', nivelNome6: 'Lontra mestre de obras', nivelNome7: 'Lontra do porto de Luma', nivelNome8: 'Lontra da frota', nivelNome9: 'Capitã do porto', nivelNome10: 'Lenda da baía',
  },
  en: {
    titulo: 'Project and process management, as a game · Otter.ops',
    voltarCf: 'Back to Code Fauna', ajustes: 'Settings', fechar: 'Close', idioma: 'Language', inicio: 'Home',
    lead: 'The port of Luma is getting a new pier and needs someone to coordinate it: scope, schedule, risks, queues and bottlenecks. With Otter the otter, you make the calls in realistic cases from an invented port, where a mistake sinks no ship, one step at a time.',
    comecar: 'Start the journey', continuar: 'Continue', continuarMissao: 'Continue: {m}', proximaMissao: 'Next mission:', primeiraVez: 'The first mission takes one minute.',
    xp: 'XP', nivel: 'Level', sequencia: 'Day streak', meta: 'Weekly goal', metaDias: '{a} of {b} days', semMeta: 'Set a goal',
    slogan: 'Plan. Improve. Deliver.', estante: 'The chart of the port of Luma', estanteTx: 'Each place in the port is a world with three missions. There are 12 places in 4 parts of 3; the last mission of each part is a challenge. Finish all three missions and the place lights up on the map.', leadCurto: 'Realistic cases in an invented port: plan, prioritise and unblock the flow, with no fear of mistakes.', estanteCurto: 'Each place is a world with three missions. Follow the string route.',
    ato: 'Part {n}', mundo: 'World {n}', missoesDe: '{a} of {b} missions', travado: 'Finish world {n} to open', aberto: 'Open', completo: 'Complete',
    gavetas: 'On the harbour master\'s shelf', revisao: 'Review', revisaoTx: '{n} questions for today', revisaoNada: 'Nothing for today', diario: 'Tips notebook', diarioTx: '{n} tips written down',
    conquistas: 'Badges', conquistasTx: '{a} of {b} badges', certificado: 'Certificate', certificadoTx: '{a}/{b} missions + final project', jaSei: 'I know a bit', jaSeiTx: 'Quick test per part',
    projeto: 'Final project', projetoTx: 'The pier opening',
    sumario: 'Contents', vaiSaber: 'By the end of this world you can', desafioAto: 'Part challenge', nova: 'New', emAndamento: 'In progress', concluida: 'Completed', pulada: 'Unlocked by the test',
    jogar: 'Play', jogarDeNovo: 'Play again', retomar: 'Resume', voltarEstante: 'Back to the map',
    passo: 'Step {a} of {b}', verificar: 'Check', seguir: 'Continue', pedirDica: 'Hint', dicaN: 'Hint {a} of {b}', exemplo: 'See the reasoning', comecarMissao: 'Start the mission',
    certo: 'That\'s it!', quase: 'Almost', ainda: 'Not yet', escolhaUma: 'Pick an option before checking.', escolhaAlgo: 'Mark at least one option.', classifiqueTodos: 'Pick a group for each item.', preenchaTudo: 'Fill in every cell.', digiteNumero: 'Type a number, such as 12 or 12.5.', treineAntes: 'Do it on the device before checking.', treineDeNovo: 'Do it on the device before checking.',
    certeza: 'Before checking: how sure are you?', certeza1: 'Guess', certeza2: 'I think so', certeza3: 'I\'m sure',
    calibrou: 'You were sure and you were right: well-calibrated confidence.', surpresa: 'You were sure and it wasn\'t that. Great: this is the surprise that teaches most.',
    casoNovo: 'New situation', casoNovoTx: 'Now without the explanation: use what the mission showed.', regraDiario: 'For the notebook', ideia: 'The idea', termos: 'New words',
    fimTitulo: 'Mission complete', fimXp: '+{n} XP', fimNivel: 'Mission mark: {n}', nivel1: 'Done with the example', nivel2: 'Done without help', nivel3: 'No help, even in the new case',
    nivelExp1: 'You made it to the end, and with the example that counts too. Whenever you like, redo it without it and the mark goes up.', nivelExp2: 'You solved the steps without help. For the top mark, play again with one wrong answer at most, and also get the new case right without a hint.', nivelExp3: 'Top mark: you solved everything without help, even the new case.',
    proxima: 'Next mission', paraEstante: 'Back to the map', retomando: 'You stopped here last time.',
    ordemCima: 'Move up', ordemBaixo: 'Move down', posicao: 'position {a} of {b}',
    textoMaior: 'Larger text', contraste: 'More contrast', animacoes: 'Animations', sons: 'Sounds', metricas: 'Anonymous metrics', metricasTx: 'They help find where people get stuck. Nothing you type leaves your device.',
    apagar: 'Delete my progress on this device', apagarQ: 'Are you sure? Click again to delete.', apagado: 'Progress deleted.', sim: 'On', nao: 'Off', auto: 'Follow the system',
    quemOtter: 'Otter, port coordinator',
    quemDavi: 'Davi, project assistant',
    quemIara: 'Captain Iara, harbour master, representing Luma City Hall, the project\'s sponsor',
    rodape: 'Otter.ops is part of Code Fauna. Free and open source.', privacidade: 'Privacy', termosUso: 'Terms of use', ementa: 'Syllabus', codigo: 'Code on GitHub',
    erroCarregar: 'Could not open the game. Try reloading the page.', semArmazenamento: 'This browser won\'t let us save progress. You can play, but it is lost when you close it.',
    nivelNome1: 'Otter on the quay', nivelNome2: 'Warehouse otter', nivelNome3: 'Crane otter', nivelNome4: 'Lighthouse otter', nivelNome5: 'Dock otter', nivelNome6: 'Site-master otter', nivelNome7: 'Otter of the port of Luma', nivelNome8: 'Fleet otter', nivelNome9: 'Harbour captain', nivelNome10: 'Legend of the bay',
  },
};

export function t(chave, vars) {
  let s = T[lang][chave] ?? T.pt[chave] ?? chave;
  if (vars) for (const [k, v] of Object.entries(vars)) s = s.replaceAll(`{${k}}`, v);
  return s;
}

// nomes dos mundos (os mesmos lugares da ementa e da carta do porto de Luma)
export const NOME_MUNDO = [
  ['Escopo', 'Scope'], ['Planejar', 'Plan'], ['Cronograma', 'Schedule'], ['Recursos', 'Resources'], ['Riscos', 'Risk'], ['Ágil', 'Agile'],
  ['Processos', 'Process'], ['Lean', 'Lean'], ['Qualidade', 'Quality'], ['Restrições', 'Constraints'], ['Mudança', 'Change'], ['Entrega', 'Deliver']];
export const nomeMundo = n => L(...NOME_MUNDO[n - 1]);
