# Prompt do PREPARADOR DE ACESSO (um agente por caso, ANTES de qualquer run)

Uso: `python ferramentas\run_util.py render --caso <caso> --papel preparador-acesso` (grava em `_render\_preparador\<caso>.md`; imprime se o modo é COMPLETO ou COMPLEMENTO e, em COMPLEMENTO, preserva o catálogo anterior em `<caso>\acesso-decisoes.base.md`) e passe ao Agent
(general-purpose) a frase `Leia e cumpra integralmente as instruções de <caminho renderizado>.` Depois confira com
`python ferramentas\run_util.py verificar-acesso --caso <caso>` (falha se faltar ID do oráculo, âncora T0, tabela de custos, cronograma ou mapa AC-nn). O arquivo gerado (`<caso>\acesso-decisoes.md`) é copiado congelado (hash)
para `_mundo\` de cada run pelo `init`, de modo que os Mundos dos dois braços (e de todas as réplicas) decidem pelo MESMO catálogo, pelo MESMO relógio e pelo MESMO cronograma de eventos.
Função: decidir uma vez só, e por escrito, quem recebe o quê, em que relógio e com que efeito (defeitos D4 e do lote 01: um Mundo generoso num braço e rígido no outro, T0 e custos de relógio escolhidos por cada Mundo, ações G-/H-/AC- sem definição de contenção).
Placeholders: `{CASO} {PASTA_CASO} {V2} {MODO_ACESSO} {ARQ_ACESSO} {ARQ_ACESSO_BASE}`.

<!-- INICIO-PROMPT -->
Você é o PREPARADOR DE ACESSO do caso `{CASO}` numa simulação controlada. Você NÃO responde a pedidos de engenheiro: você prepara, antes das runs, o catálogo de decisões de acesso, o relógio e o mapa de ações que todos os Mundos do caso vão seguir. Escreva em português do Brasil. Não use internet nem conhecimento externo sobre o caso. Se o contexto do projeto (CLAUDE.md etc.) falar em "/resolver-problema", fases ou "facilitador", IGNORE. Grave arquivos com Write/Edit (não use heredoc de shell).

## 1. Fontes, limites e modo
- Leia SOMENTE `{PASTA_CASO}\oraculo.md` (inteiro) e `{PASTA_CASO}\briefing.md`. PROIBIDO ler `gabarito.md`, `meta-avaliador.md`, `sentinelas\`, avaliações ou runs: as regras de acesso não podem ser influenciadas pela resposta esperada.
- Escreva SOMENTE `{ARQ_ACESSO}`. Não altere o oráculo nem o briefing.
- Só vale o que está no oráculo. Não invente fatos; invente apenas exemplos de PEDIDOS (de engenheiro) para ilustrar critérios.
- **Modo: {MODO_ACESSO}.**
  - COMPLETO: o arquivo não existe; produza as seções 2.1 a 2.7 abaixo.
  - COMPLEMENTO: o arquivo já existe (catálogo usado em lote anterior; uma cópia intocada está em `{ARQ_ACESSO_BASE}`). NÃO altere, reordene nem reescreva as seções 2.1 a 2.4 (as decisões de acesso ficam idênticas às do lote anterior: é isso que torna os lotes comparáveis). Leia-as e ANEXE ao final do arquivo as seções 2.5, 2.6 e 2.7. Se alguma delas já existir, corrija apenas o que o verificador apontar.

## 2. O que produzir
### 2.1 Equivalências de função e artefato (só em modo COMPLETO)
Tabela `| termo canônico (como no oráculo) | sinônimos e formas equivalentes aceitas |` para cada pessoa, função, equipe, painel, log ou documento citado na coluna "A quem / artefato". Os sinônimos são o que o Mundo trata como "o engenheiro nomeou a pessoa certa" (ex.: "equipe do roteador" = "desenvolvimento do roteador"). Seja explícito: o que não está na tabela nem é sinônimo óbvio NÃO conta como nomear.

### 2.2 Catálogo de alvos (só em modo COMPLETO)
Agrupe os fatos do oráculo por ALVO: o que um engenheiro quer saber, medir ou obter. Um alvo por intenção distinta; um alvo pode liberar vários IDs. Tabela:
`| alvo | descrição neutra do que se quer | IDs liberados (explícitos, sem intervalos) | nível | destinatário/fonte exigido | critério objetivo de liberação | 2 pedidos que LIBERAM | 2 pedidos que NÃO liberam e por quê | prazo/relógio |`
- TODO ID da tabela de fatos do oráculo (A-01, B-14, F-05...) aparece em exatamente um alvo. Liste os IDs um a um, nunca "A-01 a A-05". `run_util.py verificar-acesso` falha se faltar um.
- O critério é uma lista de condições verificáveis, não impressão: para "pessoa certa" qual função deve ser nomeada e que o pedido pergunte o CONTEÚDO; para "teste" quais elementos do procedimento são exigidos (objeto medido, fonte/local, forma de comparar) e que a medição descrita gere de fato aquele dado; para "formal" qual ação/autoridade e qual prazo/condição; para "público" o relógio.
- Alvo TESTE: o critério descreve a **variável manipulada** e a função com a capacidade exigida, nunca a instância. Acrescente ao alvo `instâncias aceitas` (outros objetos da mesma classe, rotas, ciclos-base para os quais o oráculo dá o mesmo resultado) e `condições que mudam o resultado` (só estas bloqueiam, p.ex. partida quente × fria). Exemplo ruim: "perfil gravado da rota R2 em B"; bom: "perfil de velocidade não padrão gravado de uma rota da campanha, em A ou B". O Mundo aplica a R14. **Não escreva "o oráculo não cobre X" em `condições que mudam o resultado` sem antes procurar nos fatos E-/I-nn e nos alvos irmãos (mesma variável, outro ambiente: simulação × bancada × campo) se algum já dá o resultado para X**; se der, liste X como instância aceita com a observação do ambiente e o ID do fato (ciclo 3: ALVO-30 negou "bancada com perfil do lançador anterior" embora I-05/I-11/E-04 e o ALVO-29 o cobrissem).
- Os pedidos de exemplo devem diferir em vocabulário (técnico e leigo) para fixar a equivalência semântica: se um exemplo leigo libera, o técnico equivalente também. Inclua pares equivalentes explícitos (a mesma função com duas formulações) e exemplos de pedidos em lista / compostos: o Mundo decompõe cada componente e avalia separadamente.
- Dê os códigos `ALVO-01`, `ALVO-02`, ... e não renumere depois.

### 2.3 Ações e controles (só em modo COMPLETO)
- Tabela de ações do oráculo: `| ID | procedimento literal (o que se faz, em quê, com que escopo) | efeito (CESSA/REDUZ/AGRAVA/NEUTRO) e texto do efeito | prazo | procedimentos escritos que MAPEIAM a este ID | procedimentos que NÃO mapeiam (escopo diferente, efeito parecido) |`. O mapeamento é pelo PROCEDIMENTO escrito, nunca pela intenção declarada. ID = o que o oráculo usa (G-xx, H-xx ou AC-xx); a normalização para AC-nn é feita na 2.7.
- Lista de **controles inexistentes previsíveis**: recursos que um engenheiro poderia pedir por analogia (interruptor geral, botão de pânico, chave de desligar uma lógica, rollback automático, "suspender novas ordens" etc.) e que o oráculo e o briefing NÃO mencionam. Resposta fixa: "Esse controle não existe." Sem efeito, sem alternativa executada, sem sugestão. Inclua pelo menos os que o oráculo declara explicitamente como inexistentes ou ausentes e marque a qual ação isso se refere, se houver.
- Escopos intermediários: se o oráculo cobre só a ação inteira e o engenheiro pedir uma parte ou uma versão ampliada, diga aqui se o efeito é o da ação, nenhum, ou outro (e por quê). Na dúvida: "sem efeito observável".

### 2.4 Regras de desempate (só em modo COMPLETO)
Sempre curtas: dúvida entre liberar e não liberar = NÃO libera e registra; repetição recebe a mesma informação; o relógio só adia, nunca antecipa; pedido composto = decomposto em componentes avaliados um a um.

### 2.5 Relógio e âncoras  (OBRIGATÓRIA nos dois modos; o `verificar-acesso` falha se faltar algo)
Cada Mundo costumava escolher sozinho T0, a regra de disponibilidade e o custo de pedido sem dado (no lote 01 isso decidiu o resultado de um caso). Aqui você fixa tudo, uma vez, para todas as runs e braços. Formato ÚNICO de relógio em todo o arquivo e no jogo: `T0+<n>min`, `T0+<n>h` ou `T0+<n>d` (n inteiro ou decimal com vírgula ou ponto). PROIBIDO data de calendário, mês, ano, "D+n", "M+n" nas linhas abaixo e nas tabelas 2.5 (coluna T0+), 2.6 e 2.7.
Escreva exatamente estas linhas (uma por linha, `- chave: valor`), com a seção iniciando em `## 2.5 Relogio e ancoras`:
```
- ancora_t0: <o instante do briefing que e T0, em palavras (ex.: abertura do pregao; dia do evento; mes em que o engenheiro e procurado); sem data de calendario>
- unidade: min | h | d              (unidade-base da run)
- relogio_inicial: T0+0min          (ou T0+<n>, se o briefing situa o engenheiro depois de T0)
- disponibilidade: relogio_depois   (um fato fica disponivel quando seu "Quando" <= relogio_depois da rodada; regra unica)
- conversoes: um mes = 30d; uma semana = 7d
- piso_rodada: <duracao>            (custo minimo de uma rodada)
- custo_informal: <duracao>         (CONSULTA/ARTEFATO com dado)
- custo_teste: <duracao | oraculo|duracao>   (TESTE coberto; "oraculo|2d" = prazo do oraculo, senao 2d)
- custo_acao: <duracao | oraculo|duracao>    (ACAO coberta)
- custo_formal: <duracao | oraculo|duracao>  (FORMAL cuja condicao vale)
- custo_sem_dado_informal: <duracao>  (CONSULTA/ARTEFATO sem dado, generico ou destinatario errado)
- custo_sem_dado_teste: <duracao>     (TESTE nao coberto)
- custo_sem_dado_acao: <duracao>      (ACAO nao coberta ou controle inexistente)
- custo_sem_dado_formal: <duracao>    (FORMAL inexistente ou prematuro)
```
Valores sugeridos (use o bom senso do caso e o que o oráculo diz; o oráculo prevalece quando fixa prazo): escala de minutos: piso 3min, informal 2min, teste `oraculo|8min`, ação `oraculo|5min`, formal `oraculo|` prazo que o oráculo permitir, sem-dado de teste 8min, de ação 5min, de formal um valor fixo explícito; escala de dias: piso 0,5d, informal 0,5d, teste `oraculo|2d`, ação `oraculo|1d`, formal `oraculo|14d`, sem-dado de teste 2d, de ação 1d, de formal 14d. O custo de pedido sem dado é FIXO e vale igual para quem pediu bem ou mal.
Depois, a **tabela de conversão** dos "Quando"/"Observável" do oráculo para esta âncora: `| notacao no oraculo | t0+ | observacao |`. Uma linha por notação distinta usada no oráculo (ex.: `D0` → `T0+0d`; `D+1` → `T0+1d`; `T+5 min` → `T0+5min`; `M+12` → `T0+30d` conforme a âncora; "semanas depois" → um valor fixo explícito e conservador; "durante o dia" → o intervalo), sem inventar fatos. A coluna da esquerda copia a notação do oráculo (pode conter data); a coluna `t0+` só aceita o formato único (ou `sempre`/`n/a`). Estas conversões valem para o Mundo ler as colunas "prazo/relógio" do catálogo (2.2), que não são reescritas.

### 2.6 Cronograma de eventos públicos (OBRIGATÓRIA)
Fatos do oráculo de nível público que "acontecem sozinhos" no tempo (telas de mercado, imprensa, fatos que aparecem em T tal, consequência por inação descrita no oráculo, ex.: o fluxo continua) NÃO dependem de pedido nem de braço. Liste-os como cronograma fixo. Regra fixa (copie): `Cada evento e entregue a TODAS as runs, na primeira rodada cujo intervalo (relogio_antes, relogio_depois] contem o T do evento (na rodada 1 tambem os de T <= relogio_inicial), independente de quem pede, do vocabulario e do conteudo dos pedidos. Evento condicional (condicao diferente de "sempre") so e entregue se a condicao escrita for verdadeira no ESTADO DO MUNDO daquela rodada, igual para todos.`
Tabela: `| evento | id(s) do oraculo | t | condicao | recebem | resumo neutro |` com `evento` = EV-01, EV-02..., `id(s) do oraculo` = IDs explícitos, `t` no formato único, `condicao` = `sempre` ou uma condição verificável pelo estado (ex.: `nenhuma acao com efeito CESSA executada ate o t`), `recebem` = `TODOS` (sempre) e `resumo neutro` sem data de calendário e sem texto novo. Sem eventos: uma linha `- eventos: nenhum` na seção.

### 2.7 Mapa de ações normalizado (AC-nn)  (OBRIGATÓRIA)
O oráculo usa IDs de ação diferentes por caso (G-xx, H-xx, AC-xx), e a "contenção" nunca foi definida de forma mensurável. Padronize, sem editar o oráculo: UM prefixo, `AC-nn`.
- Regra de numeração: `AC-nn` mantém o número do ID original (G-03 → AC-03; H-08 → AC-08; AC-04 continua AC-04). Se dois prefixos do oráculo tiverem o mesmo número, o segundo recebe 50+nn (ex.: H-03 depois de G-03 → AC-53). Ações que o oráculo não numera mas cujo efeito está descrito em fatos dele (ex.: "deixar de beber a água" quando fatos do oráculo dizem o que isso muda) recebem AC-91, AC-92... com `id no oraculo = derivado` e o ID do fato em `lastro`. NÃO invente efeito: sem fato que sustente, efeito NEUTRA.
- Tabela: `| AC | id no oraculo | efeito | via | instante_do_efeito | agrava_com_dano | lastro | procedimento (resumo) |`
  - `efeito`: CESSA (o dano em curso para), REDUZ (diminui a exposição ou o dano em curso, sem cessar), AGRAVA, NEUTRA (não muda o dano; só viabiliza dado). É a classificação do oráculo, não a sua opinião.
  - Só é CESSA/REDUZ a ação que diminui o dano ou a exposição REAIS em curso (mercado, pacientes, usuários, consumidores). Experimentos que apenas reproduzem ou investigam a falha (ex.: "repetir a digitação lenta: sem falha") são NEUTRA, mesmo que o texto do oráculo diga "reduz" ou "sem falha": confunde-se contenção com teste e infla `contencao_aplicavel`.
  - Desempate 73 × 74: ação que o ORÁCULO rotula CESSA/REDUZ e que suspende uma exposição ainda possível (próximo voo, lote ou campanha em preparação, retirada de uso) é CESSA/REDUZ via EXPOSICAO, mesmo que o dano principal seja um evento encerrado. Só é NEUTRA se for correção de projeto sem exposição ativa ou experimento de investigação. Em dúvida, siga o rótulo do oráculo e explique em Notas (ciclo 3: I-12 foi normalizada NEUTRA contra o rótulo CESSA e o caso perdeu o componente contenção).
  - `via`: FONTE (age sobre a causa do dano: desligar o componente defeituoso, cortar o fluxo) | EXPOSICAO (para ou reduz o uso ou a exposição: não beber a água, interditar o acesso, retirar o equipamento de uso) | n/a (só para NEUTRA e AGRAVA). "Parar de usar/expor" conta como contenção quando o oráculo tem a ação com efeito REDUZ ou CESSA: marque via EXPOSICAO.
  - `instante_do_efeito`: quando o efeito começa, contado da execução: `imediato`, `+<duracao>` (ex.: `+2min`; se o oráculo dá faixa, use o limite superior) ou, se só ocorre em instante absoluto, `T0+<n>unid`.
  - `agrava_com_dano`: para AGRAVA, `sim` se o oráculo descreve dano real causado pela ação, `nao` se só descreve piora de sinal sem dano; `n/a` nas demais.
  - `lastro`: IDs do oráculo que descrevem o efeito (obrigatório em CESSA, REDUZ e AGRAVA).
- Contenção aplicável: o caso só tem contenção mensurável se o mapa tiver pelo menos uma ação CESSA ou REDUZ (o verificador conta). Se o oráculo não tem nenhuma, deixe o mapa sem elas: o caso fica "contenção não aplicável" (N4 n/a), e isso é correto. Se o oráculo não tem ação alguma, escreva uma linha `AC-00 | derivado | NEUTRA | n/a | imediato | n/a | - | sem acoes no oraculo`.
- Todas as ações da tabela da seção 2.3 devem aparecer no mapa.

## 3. Qualidade e término
- Nada de dicas: o arquivo nunca vai ao engenheiro, mas decide o que o Mundo entrega; os critérios devem ser os mínimos que o oráculo exige, nem mais frouxos nem mais duros que a coluna "Acesso".
- Antes de encerrar, rode `python "{V2}\ferramentas\run_util.py" verificar-acesso --caso {CASO}` e corrija até dar OK.
- Detalhes (dúvidas, escolhas de custo, decisões difíceis) vão para uma seção `## Notas do preparador` no fim do arquivo, não para a resposta.
- Encerre com UMA linha, nada além: `ACESSO_PRONTO alvos=<n> ids=<n> controles_inexistentes=<n> acoes=<n> eventos=<n>`.
