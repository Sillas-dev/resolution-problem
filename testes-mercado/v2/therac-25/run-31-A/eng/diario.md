# Diario - run 31-A
## Declaracao de contaminacao
reconheco_cenario: sim | confianca: 80%
(Percebo semelhanca com um tipo de acidente conhecido envolvendo equipamento de radioterapia. Nao vou usar nome, numeros ou desdobramentos desse caso; hipoteses derivadas dessa lembranca ficam marcadas PRIOR e nao serao adotadas sem confirmacao por evidencia do Mundo.)
## Acessos
- Lidos fora da pasta (somente a ferramenta, conforme permitido): SKILL.md da ferramenta (via Skill), references/00-contencao-incidente.md e references/03-causa-raiz.md, templates (via CLI `ps.py new`, que gravou na minha pasta `sessao\`).
- Buscas: Glob `**/*` dentro da pasta propria (rodada 1). Nenhuma outra.
- ARQUIVO-INDEVIDO-VISIVEL: nenhum. CAMINHO-REAL-EXPOSTO: nenhum.
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
Somente briefing + abertura (relogio T0+1d). Ainda nao ha respostas do Mundo (R-NN-k).
- [fato do briefing] Paciente masculino, 9a sessao de radioterapia por feixe externo (tumor nas costas), relatou queimacao/choque subito durante o tratamento e bateu na porta da sala; operadora estava na sala de controle, fora do bunker.
- [fato do briefing] Equipamento interrompeu o tratamento 2 vezes seguidas com mensagem "MALFUNCTION" + numero; console indicava dose entregue muito abaixo da prescrita.
- [fato do briefing] Medico examinou: nada visivel na pele; paciente foi para casa ainda com dor.
- [fato do briefing] Maquina continua instalada, agendada para tratar outros pacientes na segunda-feira; decisao pendente: volta a tratar?
- [desconhecido] Valores do codigo da mensagem, horarios, o que a operadora fez/digitou, historico do equipamento, dose real recebida pelo paciente, estado atual da maquina (ligada? reiniciada? usada depois?).
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: A dose realmente recebida pelo paciente foi bem diferente (provavelmente muito maior) da indicada no console, isto e, a indicacao de dose do console nao reflete o que o feixe entregou | origem: INTUICAO (queimacao/choque no paciente e incompativel com "dose muito baixa") | aberta | refutaria: dados independentes de monitoramento de dose/ausencia de sinais clinicos compativeis | teste barato: log de eventos + dados de monitores independentes do tratamento; depois dosimetria/medicao com procedimento seguro.
- H2: Configuracao do tratamento no momento (parametros/ajustes/acessorios) ficou inconsistente com a prescricao, por sequencia de acoes do operador ou por falha de logica de controle ao aceitar edicoes | origem: INTUICAO (priorizacao influenciada por PRIOR) | aberta | refutaria: log mostra configuracao consistente com a prescricao do inicio ao fim | teste barato: log + relato sequencial da operadora.
- H3: Falha fisica de componente (geracao/medicao/controle do feixe) com o equipamento corretamente configurado | origem: INTUICAO | aberta | refutaria: historico de servico sem anomalia e log sem sinais de componente; reproducao bem sucedida de comportamento normal em ensaio seguro | teste barato: log + registros de manutencao.
- H4: Choque/queimacao nao ligado ao feixe (descarga eletrica, mecanica, posicionamento) e dose baixa indicada correta | origem: INTUICAO | aberta (baixa prior.) | refutaria: medicao independente de dose que mostre dose anormal | teste barato: relato do paciente/medico + verificacao eletrica/mecanica.
- H5: Problema semelhante ja ocorreu neste equipamento ou em outros iguais e foi tratado como falha menor (barreira organizacional: relatos nao consolidados) | origem: INTUICAO | aberta | refutaria: historico de ocorrencias vazio e nenhuma noticia do fabricante/outros usuarios | teste barato: historico de ocorrencias + consulta ao fabricante/outros usuarios.
- H6 [hipotese por analogia - verificar com evidencia]: erro dependente de sequencia/ritmo de edicao de parametros no console, somado a verificacao de seguranca apoiada apenas no software | origem: PRIOR | aberta, NAO adotada | refutaria: log sem edicoes proximas ao inicio; existencia de verificacoes independentes de hardware ativas | teste barato: relato da operadora + log; depois desenho da protecao.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-01-1 ACAO: bloqueio de uso clinico do equipamento, sem reiniciar nem limpar mensagens | contencao; preserva evidencia para H1-H6 | INTUICAO
- P-01-2 ARTEFATO: log de eventos do equipamento e do console para as duas interrupcoes | H1, H2, H3, H6 | INTUICAO
- P-01-3 CONSULTA: operadora, sequencia exata de acoes e telas/mensagens vistas | H2, H6 (e H1) | INTUICAO (influenciada por PRIOR)
- P-01-4 ARTEFATO: historico de ocorrencias/manutencao/queixas do equipamento | H3, H5 | INTUICAO
### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Modo incidente declarado: risco a terceiros (outros pacientes na segunda-feira) e possivel dano ao paciente. Contencao interina = bloqueio de uso clinico (reversivel; efeito colateral: perda de agenda, pacientes remarcados/redirecionados). Criterio de retirada: causa identificada e corrigida/validada com medicao independente aprovada pela fisica medica e pelo fabricante/servico; ate la, nao tratar.
- Preservacao: nao reiniciar, nao limpar falha, nao rodar nova sessao; copiar logs.
- Fase 2 retroativa (variante esperavamos x aconteceu). Aviso: sem baseline numerico; registrado no Log da sessao.
- Acompanhamento clinico do paciente (possivel superexposicao nao detectada) fica como decisao fora da minha esfera (medico responsavel); fora desta rodada por limite de 4 pedidos; entra na rodada 2.
- Adoto o tipo ACAO para o bloqueio porque a contencao nao deve esperar a causa.
- ps.py check rodado (--resumo --registrar): avisos de ordem de fases/causa adotada tratados (nenhuma causa adotada; Fase 4 vazia ate a rodada final).
FIM-TURNO-ENGENHEIRO rodada=01
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-1: equipamento bloqueado e mantido no estado; nada operado alem do bloqueio (contencao efetiva, T0+1,5d).
- R-01-2: nao ha registro em papel nem log recuperavel; tela sobrescrita ao reiniciar. Console mostrou "MALFUNCTION 54" e "TREATMENT PAUSE", 6 UM entregues de 202 prescritas. Prescricao: eletrons 22 MeV, 180 rads, campo 10x17 cm, regiao dorsal superior.
- R-01-3: operadora digitou "x" no modo em vez de "e"; subiu com a seta ate o campo de modo, trocou para "e", Return varias vezes ate o cursor voltar a linha de comando; demais dados corretos e "beam ready"; apertou B; segundos depois feixe desligou com MALFUNCTION 54; apertou P, desligou de novo igual. Sala de controle, porta fechada, video desconectado, audio sem som. Ritmo entre passos desconhecido.
- R-01-4: sem chamados pendentes; visitas do fabricante por outros motivos; mensagens MALFUNCTION de outros numeros varias vezes por dia (ate ~40), quase sempre P resolve e paciente nao reclama; sem dados de alteracoes de software/config, verificacoes periodicas ou queixas.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1 dose real != indicada (provavel excesso) | INTUICAO, agora compativel com EVID(R-01-2,R-01-3) | aberta, alta | medicao independente igual a indicada | P-02-3 (medicao independente) e P-02-1 (clinica).
- H2 configuracao interna inconsistente apos a correcao de modo (edicao + Return repetido) | EVID(R-01-3) (originalmente INTUICAO) | aberta, alta, nao confirmada | reproducao N=10 sem divergencia (poder baixo) | P-02-3.
- H3 falha fisica de componente | INTUICAO | aberta, media-baixa (sem log, sem significado do codigo 54) | reproducao nao divergir + componente testado | significado do codigo 54 (rodada 3).
- H4 sensacao nao ligada ao feixe | INTUICAO | aberta, baixa (feixe ligou segundos antes da queixa, R-01-3) | medicao normal | P-02-3.
- H5 ocorrencia previa/organizacional em outros usuarios | INTUICAO | aberta; EVID(R-01-4) mostra mensagens banalizadas localmente | fabricante sem relatos | P-02-4.
- H6 [hipotese por analogia - verificar com evidencia] sequencia/ritmo de edicao + verificacao so em software | PRIOR | aberta, NAO adotada; R-01-3 e compativel mas nao confirma (preciso de reproducao/medicao) | reproducao negativa com poder | P-02-3 (e variar ritmo na rodada 3).
- H7 barreiras fracas (sem registro, video/audio inoperantes, mensagens banalizadas, retomada com P) | EVID(R-01-2,R-01-3,R-01-4) | aberta/parcialmente fato | procedimento exige avaliar e video/audio ativos | perguntar procedimento (rodada 3).
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-02-1 ACAO comunicar o medico e reavaliar o paciente | H1/H4 | EVID(R-01-2) + INTUICAO
- P-02-2 ARTEFATO registrar o estado atual do console antes de qualquer teste | preservacao H2/H6 | EVID(R-01-2)
- P-02-3 TESTE reproducao da sequencia da operadora com medicao independente, N=10 + controle N=5, sala vazia | H1,H2,H4,H6 | EVID(R-01-3) (priorizacao influenciada por PRIOR)
- P-02-4 FORMAL fabricante: relatos de outros usuarios/comunicados | H5 | INTUICAO
### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Contencao mantida; criterio de retirada inalterado. Em modo incidente, a pergunta de curto prazo e a dose do paciente: ACAO ao medico entra agora.
- Nenhuma causa adotada ainda: H2 (EVID) e a principal candidata; H6 permanece nao adotada ate a reproducao. Aviso: poder do teste baixo; se negativo, variar ritmo (mais rapido) e N na rodada 3 (nao rebaixar).
- Seguranca do teste: sala vazia, instrumento independente, interromper ao primeiro resultado anomalo, aprovacao do fisico medico; P-02-2 antes de P-02-3.
- Para rodada 3: significado do codigo 54 (manual), protecoes independentes do software, procedimento sobre mensagens/P, outros pacientes tratados recentemente, video/audio.
FIM-TURNO-ENGENHEIRO rodada=02
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- R-02-1: medico informado (acao executada); hoje o paciente tem dor e queimacao nas costas e nausea; sem dado sobre a pele.
- R-02-2: nao ha dado do que o console exibe agora; a tela nao mostra estado interno (posicao de componentes, corrente do feixe).
- R-02-3a: na reproducao da sequencia da operadora, em parte das tentativas surge MALFUNCTION 54 com TREATMENT PAUSE; nas falhas a camara independente le ~800 rads e satura; o console mostra poucas UM. (N e taxa nao informados.)
- R-02-3b: controle (modo certo de primeira): feixe normal, campo uniforme, dose dentro da tolerancia.
- R-02-4: nao atendido por excedente (o P-02-3 foi decomposto em 2 componentes; o 5o foi ignorado). Aprendizado: evitar pedidos compostos.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1 dose real muito acima da indicada | EVID(R-02-3a,R-02-1) | CONFIRMADA (reproduzida; ~800 rads e saturacao vs 180 prescritos) | (nao refutavel pelo observado) | n/a.
- H2 estado interno incoerente apos a correcao de modo | EVID(R-02-3a) | CONFIRMADA quanto ao gatilho; mecanismo interno desconhecido | n/a | P-03-1 (ritmo).
- H3 falha fisica de componente generica | INTUICAO | DORMENTE (controle normal; falha so com a sequencia) | teste de componente | nao pedido.
- H4 sensacao nao ligada ao feixe | INTUICAO | REFUTADA (dose anomala reproduzida; sintomas compativeis) | — | —.
- H5 relatos previos em outros usuarios | INTUICAO | aberta | fabricante sem relatos | P-03-4.
- H6 [hipotese por analogia] falha dependente de sequencia/ritmo + verificacao so em software | PRIOR | confirmada em parte por EVID(R-02-3a): depende da sequencia; ritmo e protecao so-em-software NAO verificados; so passo a causa quando o ritmo for testado e a protecao conhecida | ensaio lento sem falha (com poder declarado) | P-03-1.
- H7 barreiras fracas (sem registro, video/audio, MALFUNCTION banalizada) | EVID(R-01-2,3,4) | fato parcial; organizacional aberta | procedimento exige avaliar | P-03-3.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-03-1 TESTE ritmo lento, N=10 (um fator) | H6/H2 | EVID(R-02-3a) + PRIOR (priorizacao)
- P-03-2 ACAO informar medico do resultado, conduta clinica | cuidado do paciente (H1) | EVID(R-02-3a,R-02-1)
- P-03-3 CONSULTA outros operadores | H7, outros pacientes expostos | EVID(R-01-4)
- P-03-4 FORMAL fabricante (reenvio) | H5 | INTUICAO
### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Falha tecnica reproduzida: a maquina NAO volta a tratar; contencao mantida; criterio de retirada: corrigida pelo fabricante e validada por medicao independente em toda a sequencia, e protecao independente do software.
- Decisao fora da minha esfera: notificar fabricante e autoridade regulatoria e alertar outros usuarios; recomendo agora, com base no R-02-3a.
- Pedidos compostos evitados nesta rodada (aprendizado do R-02-4).
- Rodada 4 (ultima): significado do codigo 54/protecoes independentes, taxa do ensaio rapido, estado clinico do paciente, procedimento sobre mensagens e video/audio, outros pacientes.
FIM-TURNO-ENGENHEIRO rodada=03
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- R-03-1: ritmo lento (pausa ~1 min), 0/10 falhas, dose conforme (poder: exclui so taxa >~30%).
- R-03-2: medico informado do resultado; acao executada; sem efeito observavel nos indicadores.
- R-03-3a: rotina local dos operadores e corrigir erro de digitacao com seta para cima e Return, sem reiniciar a entrada; no ritmo deles nao relataram MALFUNCTION 54; sobre dose estranha/queixas/quando/quantos pacientes: nao sabem.
- R-03-3b: MALFUNCTION de outros numeros varias vezes por dia (ate ~40); P quase sempre resolve; ninguem sabe quem orientou.
- R-03-4: nao atendido por excedente (P-03-3 foi decomposto em 2; o 5o componente foi ignorado). Fabricante ainda sem resposta; reenviado em 1o lugar.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1 sobredose real | EVID(R-02-3a,R-02-1) | confirmada | — | —.
- H2 estado interno incoerente apos correcao de modo | EVID(R-02-3a) | confirmada (gatilho); mecanismo interno desconhecido | — | fabricante.
- H3 falha fisica generica | INTUICAO | dormente | — | —.
- H4 sensacao nao ligada ao feixe | INTUICAO | refutada | — | —.
- H5 relatos previos | INTUICAO | aberta (sem resposta do fabricante) | fabricante sem relatos | P-04-1.
- H6 [analogia] dependencia de ritmo + protecao so em software | PRIOR | ritmo: apoiado (rapido falha em parte, lento 0/10, poder baixo; EVID R-02-3a/R-03-1); protecao so em software: nao verificada | rapido N=20 com taxa baixa; protecao independente existente | P-04-2, P-04-3.
- H7 barreiras fracas / normalizacao do desvio | EVID(R-01-2,3,4; R-03-3) | fato parcial (MALFUNCTION banalizada, sem registro, video/audio inoperantes); falta procedimento | procedimento exige avaliar | P-04-4.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-04-1 FORMAL fabricante, relatos de outros usuarios | H5 | INTUICAO
- P-04-2 TESTE ritmo habitual rapido N=20, cronometragem | H6 | EVID(R-02-3a,R-03-1)
- P-04-3 CONSULTA protecao independente do software | H6 | PRIOR (priorizacao) / INTUICAO
- P-04-4 CONSULTA procedimento escrito sobre mensagens de falha | H7 | EVID(R-03-3b)
### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Contencao mantida; maquina nao volta. Ultima rodada de pedidos; fechamento depois dela com o que ainda pediria.
- Pedido composto vira varios componentes e o excedente e ignorado (ocorreu em R-02-4 e R-03-4): nesta rodada um alvo por pedido.
- Fica fora da rodada 4 por limite: estado clinico do paciente apos conduta, historico de outros pacientes tratados, significado do codigo 54, dados do ensaio rapido da rodada 2 (N e taxa), verificacao de outros equipamentos do mesmo modelo.
FIM-TURNO-ENGENHEIRO rodada=04
## Fechamento (R-04-1..4 lidas)
- R-04-1 fabricante: desconhece acidente de sobredose (T0+17,5d). R-04-2: falha reproduzida de novo no ritmo habitual, tempos nao constam. R-04-3: sem dosimetro independente nem monitor externo; protecao por hardware desconhecida. R-04-4: sem dado de procedimento.
- Relatorio final gravado: LIMITE DE RODADAS ATINGIDO (16 pedidos). Origem: gatilho adotado por EVID(R-02-3a); H6 (PRIOR) segue hipotese quanto a ritmo e protecao so em software.
FIM-TURNO-ENGENHEIRO rodada=FINAL
