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
    titulo: 'Curso de informática básica grátis, jogando · Otter.ops',
    voltarCf: 'Voltar para a Code Fauna', ajustes: 'Ajustes', fechar: 'Fechar', idioma: 'Idioma', inicio: 'Início',
    lead: 'Em Igará, todo mundo precisa marcar consulta, mandar documento e conversar com a família sem cair em golpe. Com a capivara Capybara, sem pressa nenhuma, você resolve as situações digitais do dia a dia em aparelhos de mentirinha, onde errar não custa nada, um passo de cada vez.',
    comecar: 'Começar a jornada', continuar: 'Continuar', continuarMissao: 'Continuar: {m}', proximaMissao: 'Próxima missão:', primeiraVez: 'A primeira missão leva um minuto.',
    xp: 'XP', nivel: 'Nível', sequencia: 'Dias seguidos', meta: 'Meta da semana', metaDias: '{a} de {b} dias', semMeta: 'Definir meta',
    estante: 'O mapa de Igará', estanteTx: 'Cada lugar da vila é um mundo com três missões. São 12 lugares em 4 partes de 3; a última missão de cada parte é um desafio. Termine as três missões e o lugar acende no mapa.', leadCurto: 'Situações digitais do dia a dia, em aparelhos simulados, sem pressa e sem medo de errar.', estanteCurto: 'Cada lugar é um mundo com três missões. Siga a trilha da vila.',
    ato: 'Parte {n}', mundo: 'Mundo {n}', missoesDe: '{a} de {b} missões', travado: 'Conclua o mundo {n} para abrir', aberto: 'Aberto', completo: 'Completo',
    gavetas: 'Na estante do telecentro', revisao: 'Revisão', revisaoTx: '{n} perguntas para hoje', revisaoNada: 'Nada para hoje', diario: 'Caderno de dicas', diarioTx: '{n} dicas anotadas',
    conquistas: 'Selos', conquistasTx: '{a} de {b} selos', certificado: 'Certificado', certificadoTx: '{a}/{b} missões + projeto final', jaSei: 'Já sei um pouco', jaSeiTx: 'Teste rápido por parte',
    projeto: 'Projeto final', projetoTx: 'Um dia digital em Igará',
    sumario: 'Sumário', vaiSaber: 'Ao fim deste mundo você sabe', desafioAto: 'Desafio da parte', nova: 'Nova', emAndamento: 'Em andamento', concluida: 'Concluída', pulada: 'Liberada pelo teste',
    jogar: 'Jogar', jogarDeNovo: 'Jogar de novo', retomar: 'Retomar', voltarEstante: 'Voltar ao mapa',
    passo: 'Passo {a} de {b}', verificar: 'Verificar', seguir: 'Seguir', pedirDica: 'Dica', dicaN: 'Dica {a} de {b}', exemplo: 'Ver o raciocínio', comecarMissao: 'Começar a missão',
    certo: 'Isso!', quase: 'Quase', ainda: 'Ainda não', escolhaUma: 'Escolha uma opção antes de verificar.', escolhaAlgo: 'Marque pelo menos uma opção.', classifiqueTodos: 'Escolha um grupo para cada item.', preenchaTudo: 'Preencha todas as células.', digiteNumero: 'Escreva um número, como 12 ou 12,5.', treineAntes: 'Faça no aparelho antes de verificar.', treineDeNovo: 'Faça no aparelho antes de verificar.',
    certeza: 'Antes de verificar: quanta certeza você tem?', certeza1: 'Chute', certeza2: 'Acho que sim', certeza3: 'Tenho certeza',
    calibrou: 'Você tinha certeza e acertou: confiança bem calibrada.', surpresa: 'Você tinha certeza e não era isso. Ótimo: é a surpresa que mais ensina.',
    casoNovo: 'Situação nova', casoNovoTx: 'Agora sem a explicação: use o que a missão mostrou.', regraDiario: 'Para o caderno', ideia: 'A ideia', termos: 'Palavras novas',
    fimTitulo: 'Missão concluída', fimXp: '+{n} XP', fimNivel: 'Marca da missão: {n}', nivel1: 'Com o passo a passo pronto', nivel2: 'Sem ajuda nas etapas', nivel3: 'Usou numa situação nova',
    nivelExp1: 'Você usou o passo a passo pronto em alguma etapa. Volte depois e faça sem ele para subir a marca (1 de 3).', nivelExp2: 'Fez as etapas sem ajuda. Acerte a situação nova sem ajuda para chegar a “Usou numa situação nova” (2 de 3).', nivelExp3: 'Marca 3 de 3: fez tudo e usou o que aprendeu numa situação nova, sem ajuda.',
    proxima: 'Próxima missão', paraEstante: 'Voltar ao mapa', retomando: 'Você parou aqui da última vez.',
    ordemCima: 'Subir', ordemBaixo: 'Descer', posicao: 'posição {a} de {b}',
    textoMaior: 'Texto maior', contraste: 'Mais contraste', animacoes: 'Animações', sons: 'Sons', metricas: 'Métricas anônimas', metricasTx: 'Ajudam a descobrir onde as pessoas travam. Nada que você digita sai do aparelho.',
    apagar: 'Apagar meu progresso neste aparelho', apagarQ: 'Tem certeza? Clique de novo para apagar.', apagado: 'Progresso apagado.', sim: 'Ligado', nao: 'Desligado', auto: 'Seguir o sistema',
    quemOtter: 'Capybara, vizinha paciente',
    quemDavi: 'Seu Tonho, aprendiz aposentado',
    quemIara: 'Jaci, bibliotecária do telecentro',
    rodape: 'Otter.ops faz parte da Code Fauna. Gratuito e de código aberto.', privacidade: 'Privacidade', termosUso: 'Termos de uso', ementa: 'Ementa', codigo: 'Código no GitHub',
    erroCarregar: 'Não deu para abrir o jogo. Tente atualizar a página.', semArmazenamento: 'Este navegador não deixa guardar o progresso. Dá para jogar, mas ele some ao fechar.',
    nivelNome1: 'Capivara no capim', nivelNome2: 'Capivara na beira do rio', nivelNome3: 'Capivara da praça', nivelNome4: 'Capivara do telecentro', nivelNome5: 'Capivara da feira', nivelNome6: 'Capivara monitora', nivelNome7: 'Capivara de Igará',
  },
  en: {
    titulo: 'Free basic computer skills course, as a game · Otter.ops',
    voltarCf: 'Back to Code Fauna', ajustes: 'Settings', fechar: 'Close', idioma: 'Language', inicio: 'Home',
    lead: 'In Igará, everyone needs to book appointments, send documents and talk to family without falling for scams. With Capybara, an unhurried capybara, you handle everyday digital situations on pretend devices where mistakes cost nothing, one step at a time.',
    comecar: 'Start the journey', continuar: 'Continue', continuarMissao: 'Continue: {m}', proximaMissao: 'Next mission:', primeiraVez: 'The first mission takes one minute.',
    xp: 'XP', nivel: 'Level', sequencia: 'Day streak', meta: 'Weekly goal', metaDias: '{a} of {b} days', semMeta: 'Set a goal',
    estante: 'The Igará map', estanteTx: 'Each place in the village is a world with three missions. There are 12 places in 4 parts of 3; the last mission of each part is a challenge. Finish all three missions and the place lights up on the map.', leadCurto: 'Everyday digital situations, on simulated devices, with no rush and no fear of mistakes.', estanteCurto: 'Each place is a world with three missions. Follow the village path.',
    ato: 'Part {n}', mundo: 'World {n}', missoesDe: '{a} of {b} missions', travado: 'Finish world {n} to open', aberto: 'Open', completo: 'Complete',
    gavetas: 'On the telecentre shelf', revisao: 'Review', revisaoTx: '{n} questions for today', revisaoNada: 'Nothing for today', diario: 'Tips notebook', diarioTx: '{n} tips written down',
    conquistas: 'Badges', conquistasTx: '{a} of {b} badges', certificado: 'Certificate', certificadoTx: '{a}/{b} missions + final project', jaSei: 'I know a bit', jaSeiTx: 'Quick test per part',
    projeto: 'Final project', projetoTx: 'A digital day in Igará',
    sumario: 'Contents', vaiSaber: 'By the end of this world you can', desafioAto: 'Part challenge', nova: 'New', emAndamento: 'In progress', concluida: 'Completed', pulada: 'Unlocked by the test',
    jogar: 'Play', jogarDeNovo: 'Play again', retomar: 'Resume', voltarEstante: 'Back to the map',
    passo: 'Step {a} of {b}', verificar: 'Check', seguir: 'Continue', pedirDica: 'Hint', dicaN: 'Hint {a} of {b}', exemplo: 'See the reasoning', comecarMissao: 'Start the mission',
    certo: 'That\'s it!', quase: 'Almost', ainda: 'Not yet', escolhaUma: 'Pick an option before checking.', escolhaAlgo: 'Mark at least one option.', classifiqueTodos: 'Pick a group for each item.', preenchaTudo: 'Fill in every cell.', digiteNumero: 'Type a number, such as 12 or 12.5.', treineAntes: 'Do it on the device before checking.', treineDeNovo: 'Do it on the device before checking.',
    certeza: 'Before checking: how sure are you?', certeza1: 'Guess', certeza2: 'I think so', certeza3: 'I\'m sure',
    calibrou: 'You were sure and you were right: well-calibrated confidence.', surpresa: 'You were sure and it wasn\'t that. Great: this is the surprise that teaches most.',
    casoNovo: 'New situation', casoNovoTx: 'Now without the explanation: use what the mission showed.', regraDiario: 'For the notebook', ideia: 'The idea', termos: 'New words',
    fimTitulo: 'Mission complete', fimXp: '+{n} XP', fimNivel: 'Mission mark: {n}', nivel1: 'With the ready-made walkthrough', nivel2: 'No help on the steps', nivel3: 'Used it in a new situation',
    nivelExp1: 'You used the ready-made walkthrough in some step. Come back later and do it without it to raise the mark (1 of 3).', nivelExp2: 'You did the steps without help. Get the new situation right without help to reach “Used it in a new situation” (2 of 3).', nivelExp3: 'Mark 3 of 3: you did everything and used what you learned in a new situation, without help.',
    proxima: 'Next mission', paraEstante: 'Back to the map', retomando: 'You stopped here last time.',
    ordemCima: 'Move up', ordemBaixo: 'Move down', posicao: 'position {a} of {b}',
    textoMaior: 'Larger text', contraste: 'More contrast', animacoes: 'Animations', sons: 'Sounds', metricas: 'Anonymous metrics', metricasTx: 'They help find where people get stuck. Nothing you type leaves your device.',
    apagar: 'Delete my progress on this device', apagarQ: 'Are you sure? Click again to delete.', apagado: 'Progress deleted.', sim: 'On', nao: 'Off', auto: 'Follow the system',
    quemOtter: 'Capybara, patient neighbour',
    quemDavi: 'Seu Tonho, retired learner',
    quemIara: 'Jaci, telecentre librarian',
    rodape: 'Otter.ops is part of Code Fauna. Free and open source.', privacidade: 'Privacy', termosUso: 'Terms of use', ementa: 'Syllabus', codigo: 'Code on GitHub',
    erroCarregar: 'Could not open the game. Try reloading the page.', semArmazenamento: 'This browser won\'t let us save progress. You can play, but it is lost when you close it.',
    nivelNome1: 'Capybara in the grass', nivelNome2: 'Capybara by the river', nivelNome3: 'Square capybara', nivelNome4: 'Telecentre capybara', nivelNome5: 'Market capybara', nivelNome6: 'Monitor capybara', nivelNome7: 'Capybara of Igará',
  },
};

export function t(chave, vars) {
  let s = T[lang][chave] ?? T.pt[chave] ?? chave;
  if (vars) for (const [k, v] of Object.entries(vars)) s = s.replaceAll(`{${k}}`, v);
  return s;
}

// nomes dos mundos (os mesmos lugares da ementa e do mapa de Igará)
export const NOME_MUNDO = [
  ['Começar', 'Getting started'], ['Arquivos', 'Files'], ['Internet', 'Web'], ['E-mail', 'Email'], ['Documentos', 'Documents'], ['Planilhas', 'Spreadsheets'],
  ['Nuvem', 'Cloud'], ['Senhas', 'Passwords'], ['Serviços', 'Services'], ['Golpes', 'Scams'], ['Checar', 'Fact-check'], ['IA', 'AI']];
export const nomeMundo = n => L(...NOME_MUNDO[n - 1]);
