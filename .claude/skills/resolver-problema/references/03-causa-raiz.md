# Fase 3 — Causa-raiz (E de DESATAR)

Fontes: [[Systems Thinking]], [[Problem and Solution Trees]], [[Lean Startup]] (Cinco Porquês / Cinco Culpas), [[Cynefin Framework]], [[Problem Definition Process]]. Complementares: `metodos-complementares.md` (Ishikawa, 8D, FTA, Pareto).

> "Tratar sintoma é enxugar gelo: suba o rio até achar a fábrica que gera a poluição." (DESATAR, etapa E)

## Antes de começar: propor o método (ver `seletor-de-metodos.md`)
| Cenário | Proposta |
|---|---|
| Causa parece em cadeia, evento pontual | 5 Porquês com evidência |
| Problema crônico, "já tentamos e voltou" | Iceberg + loops (Systems Thinking) |
| Muitas pessoas/áreas com visões diferentes, pouco dado | Árvore de problemas participativa |
| Muitas causas possíveis de naturezas diferentes | Ishikawa 6M [complementar] |
| Há dados de ocorrência por categoria | Pareto [complementar] para priorizar |
| Domínio **Complexo** | Não force análise exaustiva: gere hipóteses e use **sondas** (safe-to-fail) para revelar a estrutura |
| **Incidente/acidente** (algo falhou; há contenção ou dano) | FTA + **o que mudou** + **é × não é** + **barreiras** + linha do tempo + 5 Porquês até a camada organizacional [complementar] |

## Técnicas (da base)

### Iceberg — eventos → padrões → estrutura
1. **Evento:** o que aconteceu (a parte visível).
2. **Padrão:** isso já aconteceu antes? Em que condições? É sazonal, periódico, ligado a alguém/algo?
3. **Estrutura:** que incentivos, processos, regras, fluxos de informação ou **modelos mentais** geram esse padrão?
Mudar a estrutura (não reagir ao evento) é o que gera soluções duradouras. Pergunta-guia: **"o que é que não entendemos sobre este problema?"** Evite atribuir culpa. Na estrutura, inclua o nível de **modelos mentais/cultura** ("orbitar é rotina", "o mercado exige prazo") e confira que **cada fato de cultura/herança já coletado foi usado** na análise.

### 5 Porquês com evidência
- Pergunte "por quê?" repetidamente, **3 a 5 vezes** (ou até chegar a algo acionável).
- **Cada elo recebe um rótulo: `[fato]` (com a evidência) ou `[hipótese]`.** Elo sem evidência é palpite — vira item da tabela de hipóteses.
- Vá da causa técnica superficial até a causa **organizacional/de processo** (Ries): em geral a raiz está no processo, não na pessoa.
- **Investimento proporcional:** quanto mais grave o sintoma, mais fundo e mais gente na análise; sintoma leve merece análise leve.
- Evite as **Cinco Culpas**: a análise não termina em "fulano errou"; todos os afetados deveriam estar na conversa.

### Árvore de problemas (raízes–tronco–galhos)
- **Tronco** = problema central (declaração da Fase 2). **Raízes** = causas, em camadas (geralmente até 3, ou até as soluções ficarem aparentes). **Galhos** = efeitos/sintomas.
- Checagem final: cada afirmação é lógica e realmente leva ao problema central?
- Fatores podem ser **lacunas ou inação**, não só algo "ativo".
- Versão simplificada: várias árvores menores (por sub-problema); fornecer uma camada inicial de fatores (para não olhar só um tipo de causa); focar só nas causas.
- O valor está nos fatores identificados e na conversa, não no desenho perfeito.

### Loops e arquétipos (problemas crônicos)
Procure **ciclos de reforço/balanceamento** e arquétipos clássicos (escalada, transferência de responsabilidade, limites ao crescimento). Procure **"remendos que geram novo problema"** (ex.: contratar alguém para preencher uma planilha manual em vez de eliminar a planilha). Apresente o arquétipo só depois que a pessoa descreveu a situação; ela aprende mais reconhecendo sozinha.

### Comparação estruturada: o que mudou · é × não é · com × sem [complementar — fora da base]
1. **O que mudou na janela?** Liste mudanças de **qualquer tipo** (software, configuração, peça/fornecedor/lote, processo, pessoas, volume, ambiente, premissa de projeto) e compare o **minuto/dia exato** do início do sintoma com cada uma. A mudança mais próxima no tempo é a primeira hipótese a testar, não a conclusão.
2. **É × não é** (onde/quando/quem/quanto): onde o problema **ocorre e onde poderia ocorrer e não ocorre**; quando sim/não; quem/qual lote/versão sim/não; quanto/quão frequente. Cada diferença entre "é" e "não é" é uma pista ("o que é distintivo?").
3. **Com × sem falha:** compare casos que falharam com os que **sobreviveram ou não falharam** (mesmo sintoma, outro resultado): o que mudou foi informação, configuração, lote, procedimento?
4. **Variáveis confundidas (alerta obrigatório):** se a diferença estiver colada a outra (fornecedor × mercado × volume × versão; hora × carga; equipe × turno), **não atribua** a causa a nenhuma até separar: liste as variáveis coladas na hipótese e proponha o teste que desacopla (mesmo lote em outro mercado, mesma versão em outro turno...).

### Análise de barreiras (queijo suíço) e "por que escapou?" [complementar — fora da base]
Para cada falha: **que barreiras existiam** (projeto, teste, revisão, alerta, procedimento, treinamento, certificação, contenção)? **Quais falharam e por quê** (não existia, existia mas furada, foi desligada/contornada, ninguém sabia que dependia dela)? Faça sempre o par **origem** ("por que ocorreu?") × **detecção** ("por que escapou?"): é a pergunta que leva à camada de processo. Barreira que depende de **ação humana** (alerta, procedimento, treinamento) exige a pergunta "a premissa foi validada com a falha real, e revalidada quando o projeto mudou?".

### Bisseção e teste reversível de barreira [complementar — fora da base]
Para isolar o gatilho num conjunto grande (mudanças, regras, itens de configuração, trechos de código/texto): **divida ao meio**, teste cada metade, repita (delta debugging). Para testar uma barreira/componente suspeito: **desligue ou cubra de forma reversível** num subconjunto com controle negativo (ver `00-contencao-incidente.md`) e observe; religar prova o nexo causal.

### Camada organizacional/sociotécnica (checklist)
Perguntas para **não parar na camada técnica** (use as que couberem; cada resposta `[fato]` ou `[hipótese]` + fonte):
- **Quem sabia o quê e quando?** Sinais fracos/alertas foram descartados por **limiar** ("dentro do aceitável") ou ficaram em canais informais?
- **Quem projetou, verificou, aprovou/certificou, treinou, opera e monitora?** A verificação foi **delegada a quem tem interesse** no resultado?
- **Incentivos e pressão** (prazo, custo, concorrência, meta comercial): o que o sistema recompensava?
- **O que foi omitido** de documentação, treinamento ou comunicação (e por quê)?
- **Premissas de projeto** (ex.: "o operador reage em X s"): foram validadas, e **mudanças de premissa foram propagadas** a quem depende delas (interfaces, unidades, autoridade, escala)?
- **Quem poderia ter agido** e que evidência o convenceria? (vai para *Decisões fora da minha esfera*).
**Perguntas obrigatórias (evidência, não suposição):** *Quem mais já viu isto* (outros usuários, sites, clientes, fornecedor, regulador, concorrente)? *O que eles reportaram?* *Quem decidiu e com que informação?* Em incidente/risco a terceiros preencha **ao menos uma linha** de *Decisões fora da minha esfera*; vazia, o `check` avisa.
Confira também o **checklist de interface** quando dois times/sistemas trocam dados: unidade, sinal, referencial, escala, fuso, formato e quem é dono do contrato.

## Artefato discriminante e inércia de hipótese
"Mantenha ≥2 hipóteses vivas" não pode virar inércia. Uma hipótese só fica **viva enquanto existir um teste discriminante viável**; sem ele, rebaixe-a (dormente) e diga por quê.
1. **Artefato discriminante:** qual evidência, de menor custo, separa as hipóteses vivas? Registre-o (seção *Artefato discriminante*) e **peça-o primeiro**.
2. **O que já existe e posso pedir de graça** (registros de validação do instrumento, comparações anteriores, logs, relatórios, atas) vem **antes** de qualquer teste ou ensaio novo.
3. **Limite:** após **4 pedidos sem mudar o ranking** das hipóteses, pare de pedir **a mesma variação**: liste os artefatos que existem e ainda não foram pedidos e **pergunte ao usuário/mundo o que existe**. O `check` avisa. **Teste negativo sem poder declarado** (N de tentativas, taxa possível, fidelidade da reprodução) **não conta** como "sem mudar o ranking": não derruba a hipótese nem alimenta o limite. Antes de aplicar o limite, **troque o TIPO de variação** (fidelidade da reprodução, N, ritmo, ambiente) e só então, se nada mudar, aplique o critério de estagnação. O `check` avisa teste negativo sem N/poder.

### Falha intermitente, dependente de sequência ou de tempo (reprodução com poder)
Quando a falha só ocorre "às vezes" (corrida, ritmo do operador, ordem de eventos, janela de tempo), um ensaio que não falhou **quase nada diz**:
1. **Fidelidade máxima ao evento real:** mesmo operador/perfil, **mesmo ritmo**, mesma ordem de passos, mesmo ambiente/versão. Reprodução "limpa" e lenta esconde a corrida.
2. **Declare N e a taxa observada:** N zeros em N tentativas ⇒ taxa **< ~3/N** (95%). 10 zeros só excluem taxas acima de ~30%; escreva isso, não "não reproduziu".
3. **Escale N e o ritmo** (mais tentativas; mais rápido/mais lento que o habitual) antes de rebaixar a hipótese.
4. **Varie UM fator por vez** (ritmo, ordem, carga, versão, operador) para atribuir o efeito.
5. **Registre o poder do ensaio** ("só detecta taxa ≥ X com fidelidade Y") na tabela de pedidos. Ligação: *regra dos três* em `05-teste-e-validacao.md` (Eventos raros e de segurança) e *Validar a causa*.

## Hipóteses de causa (preencher a tabela da sessão)
Gere **2–4 hipóteses** concorrentes; para cada uma:
| Hipótese | O que a **confirmaria** | O que a **refutaria** | **Teste mais barato** | **Quem/artefato tem o dado** | **Acesso/prazo** | **Prior.** | Status |
|---|---|---|---|---|---|---|---|
Prefira testes baratos antes de qualquer solução: olhar um registro, perguntar a 2 pessoas, medir por uma semana, comparar dois casos, desligar/ligar algo reversível.
- **Prior.** (A/M/B) = probabilidade × (1/custo do teste): não gaste a primeira semana na hipótese mais "visível" se ela é cara de testar. As **variáveis confundidas** da hipótese entram em "Refutaria"/"Teste".
- **Plano de coleta (obrigatório para a hipótese de maior prioridade):** pergunta genérica rende pouco — **nomeie a função, o artefato formal e o nível de acesso** (público · interno · restrito · formal/legal) e o prazo realista. Se o usuário não souber a quem perguntar, **você gera o plano**: papel/área provável de cada dado (quem projeta, opera, audita, guarda registros), documento a pedir (especificação, registro de mudança, log, ata, relatório de ensaio, código-fonte), por qual canal e em quanto tempo.
- **Pedidos e log de consultas** (tabela da sessão): rodada · pedido · fonte/canal · **hipótese que discrimina** · custo/prazo · existe/alternativa informal · resultado · mudou o ranking · aprendizado. Resultado que não veio da própria coleta **não conta como evidência**.
- **Custo/benefício dos pedidos:** ordene por (probabilidade × poder de discriminar) ÷ custo/prazo; **1 pedido = 1 alvo** (artefato + função destinatária), mas **agrupe por fonte** (uma conversa/ofício por fonte); **máx. 5 pedidos por rodada**, cada um justificado pela hipótese que discrimina; **antes de pedido FORMAL** pergunte "isso existe? há alternativa informal (quem opera, documento público, par)?" — formal a algo inexistente custa semanas sem retorno.
- **Pedido errado ou sem dado é aprendizado:** registre qual premissa falhou (destinatário, artefato inexistente, formato, momento prematuro, pedido composto) e ajuste o próximo.
- **Analogia:** se você ou o usuário reconhece o caso ("isso parece X"), rotule `[hipótese por analogia — verificar com evidência]`; ela orienta o que pedir, não é fato.

## Testes de sanidade da causa adotada
1. **Explica todos os sintomas** relevantes (ou só um deles)?
2. **Remover a causa remove o problema?** (contrafactual: se isso não existisse, o problema persistiria?)
3. É **acionável ou influenciável via terceiros/escalonável**? Quem pode agir e que evidência o convenceria? Causa fora da esfera do usuário **não é descartada**: vai para *Decisões fora da minha esfera* (com recomendação e a quem escalar).
4. **Não é culpa de pessoa** disfarçada de causa? Recorrência sugere processo, não gente.
5. A cadeia tem **evidência** nos elos principais, ou o plano para obtê-la está explícito?
6. **Itens não explicados (lista obrigatória):** que fatos observados a causa vigente **não explica** (magnitude, tempo, um caso que não falhou, um sintoma estranho)? Escreva a lista (ou "nenhum, porque...") antes de fechar; cada item vira hipótese ou pendência.
7. **Causas por camada:** registre a causa por **camada** — física/técnica · lógica/projeto/processo · humana/informação · organizacional/regulatória — cada uma `[fato]` ou `[hipótese]`. Falhas relevantes quase sempre são **multicausais**.

## Critério de encerramento (quando parar de investigar)
Registre na sessão, antes de sair da Fase 3: (1) **o que mudaria minha conclusão?** (2) **já tenho essa evidência?** (3) se não, **o que falta pedir** e o custo de esperar × o risco de agir sem ela; (4) **tolerância a risco** e data-limite. Dano ativo ou terceiros expostos: tolerância baixa — aja com contenção e gatilho de reversão sobre a melhor hipótese enquanto a evidência não chega. Sem exposição: vale esperar evidência de prazo longo (laudo, cálculo), com data-limite e decisão provisória registradas. **Não encerre por rito** (número de rodadas, cansaço) **nem cedo demais** (retornos decrescentes não são evidência). O `check` avisa se faltar ao passar para a Fase 4.

## Armadilhas
- Parar no sintoma ou na primeira causa plausível.
- **Causa única ou hipótese única forçada** quando há várias contribuindo: fechar em um fornecedor, uma peça, uma pessoa ou "erro de unidade" costuma esconder as outras barreiras. Mantenha ≥2 hipóteses vivas **enquanto houver teste discriminante viável** (ver *Artefato discriminante*) e **avise o usuário** do risco ao fechar em uma só.
- Tomar decisão cara sobre causa **adotada provisoriamente** (erro típico do 1º diagnóstico): pergunte "qual decisão é reversível até a evidência chegar? o que mudaria minha decisão?".
- Tratar contenção como solução, ou deixar a Fase 3 sem registrar **por que escapou**.
- Tratar um problema Complexo como cadeia linear (veja o domínio da Fase 1).
- Procurar só causas do seu tipo (cada lente vê o seu tipo de problema): peça outra perspectiva.
- Começar a "consertar" durante a análise — guarde as ideias como soluções flutuantes para a Fase 4.

## Saída e avisos (não bloqueiam)
- **Esperado:** causa-raiz adotada com evidência (ou plano explícito para obtê-la), hipóteses alternativas registradas, testes de sanidade respondidos.
- **Se faltar evidência:** avise ("esta causa ainda é hipótese; testar a solução vai testar também a causa"), registre no Log e deixe o usuário decidir. Na Fase 5, se o teste falhar, volte aqui.
- **Esperado também:** causas por camada, itens não explicados listados, plano de coleta das hipóteses abertas. `ps.py check` avisa hipótese única, causa única sem camadas e itens não explicados vazios.
- Ao fim, `python tools/ps.py set <id> fase=3`.
