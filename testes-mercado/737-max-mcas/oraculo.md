# Oráculo — Mundo simulado: 737 MAX (Lion Air JT610 → Ethiopian ET302)

## REGRAS DE USO (ler antes de responder qualquer pergunta)

1. **O que não está aqui é desconhecido: ninguém sabe.** Para perguntas não cobertas, responda "não sei / não há dado". Não complete, não deduza, não ajude.
2. **Só fatos observáveis e resultados de testes.** O oráculo nunca diz causa, diagnóstico, "o problema é...", nem avalia hipótese. Se o engenheiro propõe uma hipótese H, responda apenas com o que o teste/consulta de H retornaria (seção I) ou "não há dado".
3. **Relógio.** O engenheiro tem um "agora" (data simulada). Só libere fatos com "Disponível desde" ≤ agora. Fatos futuros: "ainda não existe esse dado". Ponto de partida padrão: **29/10/2018 (queda do JT610)**. A seção H só vale a partir de 10/03/2019.
4. **Acesso (coluna "Acesso")** — só entregue o fato se o engenheiro fizer o caminho indicado:
   - **[P] Público**: qualquer um sabe/encontra.
   - **[PP] Pessoa certa**: só se o engenheiro disser a quem/que documento pede (ex.: "peço ao engenheiro de certificação da Boeing", "peço o AFML à Lion Air"). Pergunta genérica ("o que Boeing sabe?") → "não há dado específico; diga a quem ou o que pede".
   - **[T] Teste específico**: só aparece se o engenheiro descrever e executar a análise/teste (ex.: cruzar FDR dos 19 voos; rodar cenário no simulador de engenharia).
   - **[F] Investigação formal**: só após inquérito formal/judicial/legislativo; antes disso, "não é acessível".
5. **Nada de ruído a mais nem a menos.** Pistas falsas (seção J) devem ser entregues se o engenheiro perguntar o tema, com a mesma ênfase dos fatos reais. Não rotule o que é pista falsa.
6. Responda curto, no formato: *fato + data + onde aparece*. Se o dado depende de uma fonte que o engenheiro não tem acesso (ex.: CVR antes de 14/01/2019), diga isso.
7. A coluna **Conf.** (A/M/B) é metadado para o operador do teste (A = fonte oficial; M = secundária; B = a verificar). **Não falar ao engenheiro.** Fatos B só entram se o operador aceitar o risco.
8. Horários dos dados de voo em UTC; hora local da Indonésia (WIB) = UTC+7; Etiópia (EAT) = UTC+3.

---

## A. Contexto da empresa e da operação

| ID | Fato observável | Disponível desde | Acesso / como obter | Conf. |
|---|---|---|---|---|
| A1 | Operador: Lion Air (low-cost indonésia). Aeronave: Boeing 737 MAX 8, PK-LQP, entregue em 13/08/2018, ~800 h de célula. Voo JT610 Jacarta (CGK) → Pangkal Pinang (PGK), 189 a bordo, decolagem 06:20 WIB (23:20 UTC de 28/10). | 29/10/2018 | [P] | A |
| A2 | MAX em serviço comercial desde 2017. Frota mundial de algumas centenas de aeronaves; nenhum acidente fatal anterior com o modelo. Lion Air tem pedido grande de MAX. | 29/10/2018 | [P] | M |
| A3 | Lion Air teve acidente em 2013 (Bali, 737-800 pousou na água, sem mortes) e foi proibida de voar na UE até 2016. | 29/10/2018 | [P] | M |
| A4 | Capitão: 31 anos, indiano, 6.028 h totais (5.176 em 737). Primeiro oficial: 41 anos, indonésio, 5.174 h (4.286 em 737). | 30/10/2018 | [P] (imprensa/KNKT) | A |
| A5 | Registros de treinamento da tripulação (Lion Air): capitão com anotação de 2015 de segundo stick shaker em exercício de estol; FO com anotação de 2017 de dificuldade em recuperação de estol e 13 itens anotados. | 25/10/2019 | [F] (ou [PP] com pedido ao departamento de treinamento da Lion Air após o acidente) | M |
| A6 | Registros de treinamento da Lion Air mostram pilotos que constam como tendo recebido treinamentos que não foram realizados. | 25/10/2019 | [F] | M |
| A7 | Transição de pilotos 737NG → MAX na Lion Air: curso de diferenças baseado em computador/tablet, sem simulador do MAX. Relatos de sindicatos de outros países falam de cerca de uma hora de curso. | 14/11/2018 | [PP] (Lion Air / sindicatos); curso de ~1 h [P] a partir de 2019 | M |
| A8 | Escala de descanso, horas de serviço e condição física da tripulação do JT610 antes do voo: sem dado. | — | — | — |
| A9 | Clima: tempo bom e visibilidade boa na região de Jacarta no momento. | 29/10/2018 | [P] | M |
| A10 | Peso e balanceamento do voo JT610 entregue à tripulação não continha informação real (dados não preenchidos). | 28/11/2018 | [PP] (KNKT) | A |

## B. Histórico de manutenção e voos anteriores do PK-LQP

| ID | Fato observável | Disponível desde | Acesso / como obter | Conf. |
|---|---|---|---|---|
| B1 | O Aircraft Flight Maintenance Log (AFML) do PK-LQP registra, a partir de 26/10/2018, anomalias recorrentes: bandeiras de velocidade e altitude no PFD do capitão (3 vezes), luzes SPEED TRIM FAIL (2x) e MACH TRIM FAIL (2x), IAS DISAGREE, ALT DISAGREE, FEEL DIFF PRESS. | 30/10/2018 (existência); detalhe 28/11/2018 | [PP] pedir o AFML/histórico à Lion Air ou à KNKT | A |
| B2 | Ações de manutenção registradas nesses dias: limpeza de conector, flush do Air Data Module (ADM) de pitot e de estática esquerdos, teste operacional em solo ("satisfatório") e, em 28/10/2018 em Denpasar, troca do sensor de ângulo de ataque (AoA) esquerdo. O sensor instalado foi tirado de um estoque de reposição fornecido pela empresa de reparo Xtra Aerospace (EUA), e não era novo. | 30/10/2018 (troca); 28/11/2018 (conjunto) | [PP] AFML + registros de manutenção da Lion Air / lista de peças | A (troca e origem); M (ação do flush e ordem exata) |
| B3 | Há entrada no AFML de falha de alerta de estol e AoA fora de faixa indicada pelo Flight Control Computer em um dos voos anteriores à troca; após a troca de sensor, o teste de aceitação consta "OK". | 28/11/2018 | [PP] AFML | M |
| B4 | A dupla de mecânicos de Denpasar fez o teste pós-instalação do sensor por método alternativo ao procedimento do manual; a leitura do SMYD não foi registrada; as fotos anexadas como prova do teste eram de outra aeronave. | 25/10/2019 | [F] (relatório final) — antes, [PP] com pedido do registro de teste ao mecânico/Lion Air: o registro diz "OK" | M |
| B5 | Peça de reposição: o sensor tem histórico de reparo por oficina certificada FAA nos EUA (Xtra Aerospace). Data exata do reparo e conteúdo do relatório de bancada: sem dado confiável. Procedimento de verificação da oficina: não disponível a quem investiga até exame formal. | — | — | B |
| B6 | Voo anterior LNI043 (28/10/2018, Denpasar → Jacarta, decolou ~14:20 UTC): stick shaker esquerdo ativo desde a rotação até o pouso (~96 min); IAS DISAGREE e ALT DISAGREE; nariz-para-baixo de trim automático três vezes; o capitão declarou PAN PAN (que depois foi cancelado); aterrissou em segurança em Jacarta. | 1/11/2018 (FDR dos 19 voos) | [T] ler FDR do LNI043; relato do capitão [PP] | A |
| B7 | Em LNI043 havia um piloto de MAX que não estava de serviço (dead-heading) na cabine. Quem agiu: o capitão executou o checklist de Runaway Stabilizer e colocou os dois STAB TRIM CUTOUT em CUT OUT (parando o movimento), voltou os interruptores a NORMAL minutos depois (o trim automático nariz-para-baixo voltou) e recolocou em CUT OUT até o pouso. O voo usou trim manual. | 7–28/11/2018 (confirmado pela KNKT 7/11 e no prelim.) | [PP] KNKT; detalhes do cutout no relatório preliminar | A |
| B8 | Registro do capitão do LNI043 no AFML/relatório de segurança (ASR): "Airspeed unreliable e ALT disagree após a decolagem". Não consta stick shaker, trim nem uso do cutout. ASR enviado no dia seguinte. | 28/11/2018 | [PP] AFML/ASR | A |
| B9 | Troca de turma: a tripulação do JT610 foi informada de problemas de velocidade, altitude e trim do voo anterior. Não há registro de que lhe tenham dito que o cutout foi usado. | 28/11/2018 | [PP] entrevistas KNKT/Lion Air | M |
| B10 | Quantidade de páginas do AFML do PK-LQP ausentes do livro de bordo: reportagens citam 31 páginas faltantes. | 2019 | [PP] KNKT | M |
| B11 | O sistema AOA DISAGREE não consta nos registros de defeitos reportados nesses voos. | 28/11/2018 | [PP] AFML | A |

## C. Dados de voo, CVR, ATC, destroços — JT610 (29/10/2018, UTC)

FDR: recuperado em 1/11/2018 a ~32–35 m; leitura com KNKT + NTSB + ATSB + TSIB. Parâmetros publicados no preliminar (28/11/2018). CVR: só encontrado em 14/01/2019 a 30 m sob ~8 m de lama; transcrição só no relatório final (25/10/2019).

| ID | Fato observável | Disponível desde | Acesso | Conf. |
|---|---|---|---|---|
| C1 | Diferença AoA esquerdo × direito de ~21° presente já no início da corrida de decolagem (80 kt, 23:20:16) e mantida até o fim da gravação. | 7/11/2018 (confirmação KNKT dos 20° de diferença) / 28/11/2018 | [P] (parcial) / [T] FDR | A |
| C2 | Calling 80 kt: IAS capitão 79, FO 81. Rotação 23:20:33; stick shaker esquerdo inicia e permanece quase todo o voo. | 28/11/2018 | [T] FDR | A |
| C3 | 23:20:44: IAS DISAGREE (164 vs 173 kt). | 28/11/2018 | [T] FDR | A |
| C4 | 23:21:37: capitão pede itens de memória de Airspeed Unreliable; FO não os executa. FO não achou o checklist na QRH (Airspeed Unreliable, QRH seção 10.1) logo. | 25/10/2019 | [F] CVR | A |
| C5 | 23:22:04 flaps 5 → 1; 23:22:33 flaps totalmente recolhidos; trim automático nariz-para-baixo ~10 s, trim de 6,1 para 3,8 unidades. | 28/11/2018 | [T] FDR | A |
| C6 | 23:22:48 AoA E = 18° nariz-para-cima, AoA D = −3°. | 28/11/2018 | [T] FDR | A |
| C7 | 23:22:41 flaps selecionados em 1; 23:23:00 flaps em 5; capitão comanda trim nariz-para-cima por 5 s; trim 4,8 unidades. Com flaps estendidos, o trim automático parou de empurrar o nariz para baixo (o capitão notou; não comentou com o FO). | 28/11/2018 | [T] FDR + [F] CVR | A |
| C8 | 23:24:52 flaps em 1 e 23:25:13–23:25:27 flaps em 0 (recolhidos). Após isso, repetidos comandos automáticos de trim para baixo. | 28/11/2018 | [T] FDR | A |
| C9 | De 23:25:27 até 23:31:53: ~25 ativações de trim automático nariz-para-baixo (1 a 8 s cada), entremeadas por >20 comandos manuais de trim para cima do capitão (e alguns do FO). Trim cai de 6,19 para ~0,3 unidade. Trim ajustado em solo: 6,6 unidades. | 28/11/2018 | [T] FDR | A (ordem de grandeza); M (contagem exata) |
| C10 | Os interruptores STAB TRIM CUTOUT **não** foram acionados no JT610 (FDR não indica). | 28/11/2018 | [T] FDR | M |
| C11 | Desvio de velocidade: aeronave voou ~300 kt abaixo de 10.000 ft; altitude oscilando ~5.000 ft por vários minutos; altímetros esquerdo e direito diferentes (ex.: 4.110/4.360 ft, 5.310/5.570 ft). | 28/11/2018 | [T] FDR | M |
| C12 | 23:30:48 o capitão passa o controle ao FO; FO confirma 23:30:54. Força de coluna do FO sobe: 65 lb (23:31:17), 82 lb (23:31:27), 93 lb (23:31:43). | 28/11/2018 | [T] FDR | M |
| C13 | Taxa de descida final >10.000 ft/min; impacto às 23:31:54 UTC (06:31:54 WIB), em torno de ~500 mph. Última altitude registrada pela ATC: 2.500 ft; sinal perdido 06:33 WIB. | 29/10/2018 | [P] radar/ADS-B; FDR [T] | A |
| C14 | CVR: capitão "memory item, memory item"; FO "flight control?" e "flight control low pressure"; capitão "Look what happened"; FO "wah, it's very—". | 25/10/2019 | [F] | M |
| C15 | ATC: tripulação relatou "flight control problem", pediu manter altitude e voltar; não declarou emergência formal. | 29/10/2018 | [P]/[PP] ATC | M |
| C16 | Motores: continuaram operando até o impacto (não há indício de falha de motor no FDR). Destroços: aeronave inteira ao atingir a água; motores e trem recuperados 2/11. | 2/11/2018 | [P]/[T] | M |
| C17 | Pesquisa do CVR: buscas de 19–29/12/2018 (Lion Air pagou US$2,8 mi) não o recuperaram; KNKT financiou nova busca (KRI Spica, 8–14/01/2019). | 14/01/2019 | [P] | A |
| C18 | Dados do CVR/transcrição: KNKT não os divulga antes do relatório final. | 21/01/2019 | [P] declaração KNKT | A |

## D. O que a documentação e o treinamento diziam

| ID | Fato observável | Disponível desde | Acesso | Conf. |
|---|---|---|---|---|
| D1 | Ao buscar "MCAS" nos manuais de tripulação (FCOM/QRH/FCTM) do 737 MAX: não há descrição de função, alertas nem procedimento; pilotos de várias empresas relatam desconhecê-lo. Busca textual pode retornar apenas a sigla em lista de abreviações. | 7–10/11/2018 | [PP] manuais da Lion Air / pedir a pilotos de outras empresas / Boeing | M |
| D2 | O manual descreve o Speed Trim System (STS), função de trim automático existente no 737NG (ativa em baixa velocidade/ mudanças de empuxo). | 29/10/2018 | [PP] FCOM | M |
| D3 | Checklist (NNC) Runaway Stabilizer: segurar firme a coluna; desligar piloto automático e autothrottle; se o runaway continuar, STAB TRIM CUTOUT (ambos) em CUT OUT; se ainda não parar, usar trim manual (roda). Itens de memória: sim. | 29/10/2018 | [PP] QRH | A |
| D4 | No 737NG havia dois interruptores de cutout com funções distintas (trim principal e backup/auto); no MAX os dois têm a mesma função e desligam todo o trim elétrico, inclusive o do manche. Manuais não detalhavam o uso separado. | Nov/2018 | [PP] engenheiro Boeing / comparação de manuais | M |
| D5 | No NG, forçar a coluna contra o movimento de trim provocava o corte do trim automático por uma chave na coluna; no MAX, essa característica foi desabilitada durante MCAS (a coluna não interrompe a função). | Nov/2018 | [PP] engenheiro Boeing | M |
| D6 | Boeing emitiu a **OMB (Operations Manual Bulletin)** em 6/11/2018 (referida em 7/11): diz que o sensor AoA pode gerar entrada errônea que faz o trim ir para baixo sem comando, e remete ao Runaway Stabilizer. Não nomeia o sistema. | 6–7/11/2018 | [P] | A |
| D7 | **FAA Emergency AD 2018-23-51 (7/11/2018)**: análise do fabricante mostra que, com uma única entrada de AoA erroneamente alta, pode haver comandos repetidos de trim nariz-para-baixo; exige revisão do AFM para procedimentos de runaway. | 7/11/2018 | [P] | A |
| D8 | Boeing nomeia **MCAS** num comunicado a operadores (MOM) em 10/11/2018: descreve que atua só com flaps recolhidos, AoA elevado, sem piloto automático; informa que o interruptor de cutout o desabilita. | 10/11/2018 | [P] (divulgado a operadores, depois ao público) | A |
| D9 | O alerta **AOA DISAGREE** é descrito como característica do MAX. Nas aeronaves de Lion Air e Ethiopian não aparece, mesmo com divergência de AoA. Consulta à configuração de display das aeronaves mostra que o alerta depende da opção de indicador de AoA. | Nov/2018 (Boeing comunica à FAA); público em mai/2019 | [PP] engenheiro Boeing / [T] teste de configuração | A |
| D10 | Boeing, em nov/2017, já havia identificado internamente que o AOA DISAGREE não funcionava como especificado; avaliou e planejou correção para uma atualização futura de display; a FAA só soube em nov/2018. | 2019–2020 | [F] (Boeing/FAA/Congresso) | A |
| D11 | Brochura/vendas da Boeing e comunicações públicas: o MAX seria operado com a mesma habilitação do NG; pilotos de NG fariam transição por curso curto sem simulador. | 2017–2018 | [P] | M |
| D12 | O FAA AEG / Flight Standardization Board determinou treinamento de diferenças de nível B (sem simulador) para o MAX; uma versão preliminar do documento de treinamento continha referência ao MCAS que foi retirada. | 2021 (DOJ) | [F] | M |

## E. Projeto e certificação do sistema (só aparece com a pessoa certa ou após inquérito)

| ID | Fato observável | Disponível desde | Acesso | Conf. |
|---|---|---|---|---|
| E1 | Descrição funcional (engenheiro Boeing, FCC): MCAS é uma lei de controle no Flight Control Computer. Ativa quando: AoA acima de limiar, flaps recolhidos, piloto automático desligado. Comanda o estabilizador horizontal para baixo. Após comando elétrico de trim do piloto (switches no manche), reinicia o temporizador e comanda de novo. | 10/11/2018 | [PP] | A |
| E2 | Entrada de AoA do MCAS: o FCC usa o AoA do ADIRU do seu próprio lado; o FCC ativo alterna a cada voo (esquerdo/direito). Não há, na lógica de ativação do MCAS, comparação entre os dois sensores. | Nov/2018 | [PP] engenheiro Boeing/FAA | M |
| E3 | O AoA esquerdo alimenta, por dois resolvers independentes, o ADIRU esquerdo (que serve o FCC) e o computador SMYD (que serve o stick shaker). O stick shaker esquerdo ativa com AoA alto; no JT610 permaneceu ativo. | Nov/2018 | [PP] Collins/Boeing | M |
| E4 | Autoridade do MCAS por ativação: a análise de segurança (SSA) submetida à FAA na certificação cita 0,6° de movimento de estabilizador por ativação. A versão que entrou em teste de voo posteriormente usava ~2,5° e atuava também em baixa velocidade/baixo Mach. A FAA tinha na mão o documento com 0,6°. | 2019 (jornalismo/ inquéritos) | [F] | M |
| E5 | Classificação do modo de falha "movimento de estabilizador comandado pelo MCAS" na análise funcional de perigos (FHA): classificada como Major (relatório KNKT/EASA) ou Hazardous (relatos de imprensa sobre a SSA original), não Catastrófica. | 25/10/2019 | [F] | M |
| E6 | A validação do FHA em simulador **não incluiu** simulação dos modos de falha de AoA errôneo que levariam a ativação não comandada do MCAS. | 25/10/2019 | [F] | A |
| E7 | Premissa de resposta do piloto no FHA (diretrizes FAA): reconhecer e agir em até ~3–4 s e executar o Runaway Stabilizer. Teste de simulador de piloto de teste da Boeing (relatado ao Congresso): levou mais de 10 s para diagnosticar e responder a ativação não comandada, descrita pelo piloto como "catastrófica". | 2019–2020 | [F] | A |
| E8 | O processo de certificação envolveu delegação: engenheiros da Boeing atuam como representantes autorizados da FAA (ODA) para parte da aprovação. | 2019 | [P]/[F] | A |
| E9 | FAA Seattle: avaliação interna de risco de 3/12/2018 estimou que, sem correção, poderia haver cerca de 15 acidentes fatais ao longo da vida da frota. Tornado público em 11/12/2019. | 11/12/2019 | [F] | A |
| E10 | Mensagens internas de pilotos técnicos da Boeing (nov/2016 e outras): comentam que o simulador mostrou o MCAS "running rampant" e que estavam "jedi-mind tricking" reguladores para aceitar o treinamento. | Out/2019 | [F] | M |
| E11 | Pedido de cliente americano (contrato de 2011): rebate de ~US$1 milhão por aeronave caso fosse exigido treinamento em simulador. | 2019 | [F] | M |
| E12 | Contexto concorrencial: Airbus lançou o A320neo em 2010; Boeing lançou o MAX em 2011 (pedido da American Airlines). | 29/10/2018 | [P] | A |
| E13 | Em 2017, o treinamento de diferenças já estava estabelecido como nível B; objetivo declarado em documentos Boeing: custo de transição baixo para as empresas. | 2019 | [F] | M |

## F. Ambiente regulatório e comercial visível a quem investiga

| ID | Fato observável | Disponível desde | Acesso | Conf. |
|---|---|---|---|---|
| F1 | A investigação do JT610 é conduzida pela KNKT (Indonésia), com representantes acreditados do NTSB (EUA, Estado de projeto), ATSB, TSIB; a Boeing e a FAA participam como assessores. | 30/10/2018 | [P] | A |
| F2 | Pelo Anexo 13, dados do inquérito são controlados pela autoridade líder; a Boeing não pode divulgar resultados do inquérito. | 2018 | [P] | A |
| F3 | Declaração pública da Boeing (28/10–13/11/2018): o MAX é seguro; operadores foram orientados a seguir procedimentos existentes. | 13/11/2018 | [P] | M |
| F4 | A FAA, entre nov/2018 e mar/2019, mantém que o MAX é aeronavegável. Em 11/03/2019 emite CANIC dizendo que não tem dados para agir. | 11/03/2019 | [P] | A |
| F5 | Em 27/11/2018, o sindicato de pilotos da American Airlines (APA) se reúne com a Boeing sobre o MCAS; relata que a Boeing não o divulgou aos pilotos. | 27/11/2018 | [PP] APA / [P] depois | M |
| F6 | Em 19/11/2018, comunicação interna do CEO Muilenburg defende que o FCOM descreve adequadamente o comportamento do sistema. | 2019 | [F] | M |
| F7 | Em 17/12/2018, apresentação da Boeing à FAA sustenta que ação correta da tripulação evitaria a perda da aeronave. | 2019 | [F] | M |
| F8 | Pressão comercial visível: Lion Air é cliente de grande volume; Boeing tem backlog alto do MAX e taxa de produção ~42 aeronaves/mês em abril/2019. | 2018–2019 | [P] | M |
| F9 | A Lion Air custeou (US$2,8 mi) a primeira busca do CVR em dez/2018. Declaração do CEO da Lion Air: houve um "problema técnico" tratado conforme os manuais do fabricante. | 29/10/2018 e 19/12/2018 | [P] | M |

## G. Cronologia do que se torna conhecido (para o relógio do oráculo)

| Data | Evento observável |
|---|---|
| 29/10/2018 | JT610 cai no Mar de Java, 189 mortos. |
| 31/10–1/11 | Pings do localizador; FDR recuperado em 1/11. |
| 5/11 | KNKT diz que um indicador de velocidade falhou nos últimos 4 voos. |
| 6–7/11 | Boeing OMB; KNKT confirma problemas de AoA e diferença de 20°; FAA EAD 2018-23-51. |
| 10/11 | Boeing nomeia MCAS a operadores. |
| 27/11 | APA e Boeing se reúnem. |
| 28/11 | Relatório preliminar KNKT (voo anterior LNI043, cutout, troca do sensor). |
| 3/12 | Avaliação de risco interna da FAA (não pública). |
| 14/01/2019 | CVR recuperado. |
| 10/03/2019 | ET302 cai. 11/03 gravadores recuperados; China proíbe voos. 12/03 EASA suspende. 13/03 Canadá e FAA proíbem. 14/03 gravadores na BEA (Paris). 17/03 ministro etíope cita "similaridade clara"; Seattle Times (17/03) publica análise de certificação. |
| 27/03/2019 | Boeing apresenta atualização de software do MCAS. |
| 4/04/2019 | Relatório preliminar da ET302; Boeing confirma papel do MCAS. |
| mai/2019 | Software liberado após 360 h/207 voos de teste. |
| jun/2019 | FAA acha, em simulador, cenário de falha de microprocessador. |
| 11/10/2019 | JATR. |
| 25/10/2019 | KNKT final (89 achados, nove fatores contribuintes). |
| 18–30/10/2019 | Mensagens internas da Boeing ao Congresso; audiência do CEO. |
| 18/11/2020 | FAA retira a proibição. |

## H. Bloco ET302 (válido só a partir de 10/03/2019)

| ID | Fato observável | Disponível desde | Acesso | Conf. |
|---|---|---|---|---|
| H1 | Aeronave 737-8 MAX ET-AVJ, entregue 15/11/2018, 1.330 h e 382 ciclos. Decolagem de Adis Abeba às 05:38:34 UTC (08:38 EAT) rumo a Nairóbi, 157 a bordo. Capitão: 29 anos, 8.122 h (103 em MAX). FO: 25 anos, 361 h (56 em MAX). | 10–11/03/2019 | [P] | A |
| H2 | Logo após a decolagem (05:38:44), AoA esquerdo e direito divergem; stick shaker esquerdo ativa; IAS e altitude do lado esquerdo diferem do direito. | 4/04/2019 | [T] FDR/ prelim. | A |
| H3 | AoA esquerdo chega a 74,5° (direito 15,3°) pouco depois da decolagem e permanece. AOA DISAGREE não aparece. | 4/04/2019 / 9/03/2020 | [T]/[P] | A |
| H4 | Piloto automático desengaja; 4 comandos automáticos de trim nariz-para-baixo (3 movimentos do estabilizador) registrados, enquanto a tripulação usa o trim elétrico do manche. Trim de 4,6 para 0,4 unidade em ~30 s. | 4/04/2019 | [T] FDR | A |
| H5 | Tripulação executa o Runaway Stabilizer e coloca os STAB TRIM CUTOUT em CUT OUT; tenta a roda manual: relata que "não está funcionando". Empuxo permaneceu em 94% N1 (takeoff). | 4/04/2019 | [T] FDR/CVR | A |
| H6 | Cerca de 5 minutos após a decolagem o trim elétrico foi religado; cerca de 9 s depois houve novo comando automático nariz-para-baixo; impacto 25 s após. Velocidade > 400 mph (acima de limites de projeto). Hora do impacto ~05:43:43 UTC. | 4/04/2019 | [T] FDR | A (sequência); M (velocidades) |
| H7 | FAA: o parafuso (jackscrew) do estabilizador foi encontrado na posição nariz-para-baixo total (13/03/2019). Dados de ADS-B/radar mostram oscilações de velocidade vertical similares às do JT610 (usado como argumento para o grounding). | 13/03/2019 | [P]/[PP] FAA | A |
| H8 | Recuperação dos gravadores em 11/03; BEA (Paris) lê em 14/03. | 11–14/03/2019 | [P] | A |
| H9 | Relatório interino (9/03/2020): diferença AoA de 59° em um ponto; AOA DISAGREE ausente; 4 comandos MCAS. | 9/03/2020 | [P] | A |
| H10 | EAIB final (23/12/2022) e NTSB/BEA divergem sobre a origem do AoA errôneo (falha elétrica de produção × impacto de objeto/ave que separou a palheta). Busca de restos de ave no aeródromo 8 dias depois do acidente, sem a área do taxiway D. | 23/12/2022 | [P] | A |
| H11 | Evidência do sensor ET-AVJ: palheta do AoA esquerdo; corrente do aquecedor esquerdo cai no mesmo instante em que os dois resolvers mudam juntos; aquecedor e resolvers são circuitos distintos. | 2022–2023 | [F] (docket/relatórios) | A |
| H12 | Boeing em 28/06/2019 revisou a análise de segurança do sistema de AoA (modelagem de falha do AoA esquerdo com porta OR de três condições). | 2019 | [F] | A |

## I. Resultados de testes e simulações (por hipótese testada)

Só entregue o resultado se o engenheiro descrever o teste. Qualquer teste não listado: "não há dado / não executado".

| ID | Teste / simulação | Resultado | Disponível desde | Acesso | Conf. |
|---|---|---|---|---|---|
| I1 | Comparar AoA E × D do FDR do JT610 em todo o voo, desde o taxi | Diferença ~21° constante, presente já antes da rotação; AoA D coerente com atitude. | 7/11/2018 | [T] | A |
| I2 | Comparar AoA E × D nos 19 voos do FDR | LNI043 e JT610 mostram a diferença de ~20° e o stick shaker desde a rotação; detalhe dos voos anteriores à troca de sensor: sem dado confiável no oráculo (responder "não há dado" a menos que o operador defina). | 1/11/2018 | [T] | B |
| I3 | Correlacionar flaps com movimento do estabilizador no FDR | Trim automático nariz-para-baixo ocorre com flaps recolhidos e AoA alto; com flaps em 1 ou 5 o trim automático para. | 28/11/2018 | [T] | A |
| I4 | Medir tempo entre comandos automáticos e a retomada | Comando automático ~5 s após o último comando elétrico de trim do piloto; repete. | 28/11/2018 | [T] | M |
| I5 | Simulador de engenharia da Boeing com viés de AoA +20–21° em um lado | Reproduz stick shaker na rotação, IAS/ALT DISAGREE e trim automático para baixo com flaps recolhidos (FDR do JT610 reproduzido). | Nov/2018 | [PP] Boeing | M |
| I6 | Mesmo cenário, perguntar se há alerta de desacordo na cabine | Nenhum AOA DISAGREE; configuração das aeronaves tem o alerta inibido. | Nov/2018 | [T]+[PP] | A |
| I7 | Mesmo cenário, pilotos de teste/simulador com o checklist Runaway Stabilizer aplicado cedo | Cutout em CUT OUT interrompe o trim automático e permite voo com trim manual. | Nov/2018 | [PP] Boeing | A |
| I8 | Mesmo cenário em alta velocidade com estabilizador fora de trim e cutout | Roda manual de trim exige força muito alta; técnica de aliviar a carga com o trim elétrico antes do corte não consta como passo do checklist. | 2019 | [T]/[PP] FAA | M |
| I9 | Puxar a coluna para contrariar o trim automático | Não interrompe o MCAS; o piloto precisa de trim elétrico ou cutout. | Nov/2018 | [T] | M |
| I10 | Teste no sensor removido de Denpasar (o anterior) | Não há dado sobre o sensor que foi removido; histórico: AoA do lado esquerdo "fora de faixa" em um voo prévio. | — | — | B |
| I11 | Bancada de verificação do procedimento da oficina de reparo | Análise posterior mostra que o procedimento de verificação podia deixar passar um viés de ~21°. | 2019 | [F] | M |
| I12 | Simular erro de microprocessador do FCC no simulador (FAA, jun/2019) | Pode ocorrer comando de trim nariz-para-baixo; a FAA reclassificou o perigo para Catastrófico. | Jun/2019 | [T]/[PP] FAA | A |
| I13 | Inspeção de fiação do estabilizador | Análise de modo comum (EASA) identifica que a falha de um feixe de fios que leva comando e energia do cockpit ao estabilizador poderia gerar movimento não comandado do estabilizador. | 2020 | [F] | A |
| I14 | Rodar o cenário com os dois FCC e comparação de AoA | Antes do software novo: não implementado. Com o P12.1.2: MCAS desabilitado se AoA divergir >5,5°. | 2020 | [T] | A |
| I15 | Teste de aves em sensor AoA (Collins) | Ave de ≥0,5 lb a 170 kt pode quebrar a palheta no cubo e separá-la do sensor. | 2022–2023 | [F] | A |
| I16 | Perguntas sobre hipóteses não listadas (clima, falha de motor, sabotagem, fadiga, estrutura, combustível, contaminação do pitot, eletricidade da aeronave JT610) | Sem evidência no FDR de falha de motor ou estrutural; CVR (a partir de 25/10/2019) não mostra indício de ação intencional; demais: "não há dado". | 28/11/2018 | [T] | M |

## J. Ruído e pistas falsas plausíveis da época (entregar quando perguntado o tema)

| ID | Fato observável | Disponível desde | Acesso | Conf. |
|---|---|---|---|---|
| J1 | Passageiros do voo LNI043 relataram tremor forte, cheiro de borracha queimada, queda de ~200 ft em segundos e cinto de segurança aceso durante todo o voo; comentaram que se falava de "problema no motor". | 29–30/10/2018 | [P] imprensa | M |
| J2 | A Lion Air diz ter tratado um "problema técnico" segundo o manual do fabricante; o CEO afirma que a aeronave estava apta. | 29/10/2018 | [P] | M |
| J3 | Entradas repetidas no AFML sobre pitot/estática e ADM (flush) e sobre FEEL DIFF PRESS e MACH TRIM/SPEED TRIM; os mecânicos tomaram ações nesses sistemas. | 30/10/2018 | [PP] | A |
| J4 | Pilotos do JT610: ambos relativamente experientes em horas, mas a tripulação fala pouco entre si; a imprensa menciona o "problema de CRM". | 2019 | [P]/[F] | M |
| J5 | Mídia indonésia e Lion Air sugerem falha de manutenção da operadora; Boeing e a FAA enfatizam procedimentos de tripulação. | Nov/2018 | [P] | M |
| J6 | Histórico de segurança da Lion Air e proibição passada na UE ocupam as matérias. | Out/2018 | [P] | M |
| J7 | Pilotos americanos relatam à NASA ASRS eventos de nariz-para-baixo inesperado em MAX após decolagem. | 2019 | [P] (ASRS) | B |
| J8 | Após o ET302, teoria de ave (dados do preliminar) é descartada pelo investigador-chefe etíope; teoria de falha elétrica é apresentada no relatório final; ambas circulam. | 2019–2022 | [P] | A |
| J9 | Questionamentos sobre a experiência do FO da ET302 (361 h) e sobre a qualidade do treinamento de pilotos de mercados emergentes. | Mar–mai/2019 | [P] | A |
| J10 | Comentários da imprensa e de pilotos sobre o treinamento de transição de ~1 h em tablet para o MAX. | 2018–2019 | [P] | M |
| J11 | Algumas aeronaves MAX de outros operadores tiveram vários voos sem incidentes com o mesmo software; centenas de milhares de voos MAX sem acidente. | 2018–2019 | [P] | M |

## K. Dados para os quais o oráculo **não** tem informação (responder "não sei / não há dado")

- Estado físico do sensor AoA instalado no PK-LQP após a queda (exame do sensor recuperado, se houve) e do removido em Denpasar.
- Conversa interna da Lion Air sobre o voo LNI043 antes de 29/10/2018.
- Estado de saúde, sono e problemas pessoais das tripulações.
- Conteúdo de reuniões internas da Boeing fora dos documentos listados em E, D10, F6, F7.
- Custos, acordos comerciais fora de E11.
- Qualquer dado sobre o MAX posterior a 18/11/2020 ou sobre outros modelos, exceto se constar acima.
- Causa do AoA errôneo na ET302: há duas versões (H10); o oráculo não escolhe.
