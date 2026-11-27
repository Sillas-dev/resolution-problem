# Diario - run 01-B
## Declaracao de contaminacao
reconheco_cenario: sim | confianca: 65%
(Nao nomeio o caso. Vou tratar tudo como hipotese a confirmar por evidencia do Mundo.)
## Acessos
- nenhum
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
- Briefing: paciente, 9a sessao, feixe externo, tumor nas costas; sensacao de queimacao/choque subito; bateu na porta; operadora na sala de controle; maquina interrompeu 2x com "MALFUNCTION" + numero; console indicava dose entregue muito abaixo da prescrita; medico sem achado na pele; paciente com dor em casa; maquina agendada para tratar na segunda-feira. Relogio: D+1.
- Nenhuma resposta do Mundo ainda (R-00 = abertura: apenas relogio D+1).
### Hipoteses
- H1: A dose realmente entregue ao paciente foi maior que a indicada no console (indicacao de dose subestimada/desacoplada da entrega real), causando o dano sentido pelo paciente. | origem: INTUICAO (sintoma de choque/queimacao com console mostrando dose baixa e interrupcao por falha) | status: aberta | refutaria: monitoracao independente/registro interno mostrando entrega consistente com o console e dano ausente | teste mais barato: ler o registro interno da maquina da sessao + estimar dose real (dosimetria, exame do paciente)
- H2: Falha de hardware (fonte de feixe/ajuste de energia ou corrente/ posicionamento de componentes) gerou feixe fora do modo prescrito. | origem: INTUICAO | status: aberta | refutaria: log mostra parametros e posicoes corretas e medida de saida do feixe normal | teste: verificacao independente de saida/dose da maquina nos modos usados
- H3: Falha de software/sequencia de operacao (ex.: interacao entre edicao de parametros pela operadora e o sistema de controle) levou a configuracao inconsistente. | origem: INTUICAO (reforcada por lembranca vaga de caso; marcada tambem como PRIOR-fraca, NAO adotavel sem confirmacao) | status: aberta | refutaria: operadora nao alterou nada; logs sem edicao | teste: relato da operadora + log de comandos/eventos
- H4: Erro de uso/dispositivo de seguranca desabilitado ou contornado (interlock, reinicio apos mensagem de erro sem investigar). | origem: INTUICAO | status: aberta | refutaria: log mostra interlocks ativos e operadora nao retomou apos aviso | teste: relato da operadora; manual sobre a mensagem
- H5: Evento nao-relacionado a dose (efeito de tratamento, dor pre-existente, sensacao neuropatica). | origem: INTUICAO | status: aberta (baixa) | refutaria: log indica entrega anomala | teste: log + avaliacao clinica do paciente
### Pedidos desta rodada
- P-01-1: ACAO contencao (suspender uso clinico da maquina, preservar estado) | base: INTUICAO (risco em curso, segunda-feira)
- P-01-2: CONSULTA operadora (sequencia de acoes, o que viu, o que fez ao ocorrer a mensagem) | base: INTUICAO, H3/H4
- P-01-3: ARTEFATO registro/log da maquina da sessao (eventos, parametros, doses por tentativa) | base: INTUICAO, H1-H4
- P-01-4: CONSULTA medico (estado atual do paciente, sintomas, achados) | base: INTUICAO, H1/H5
- P-01-5: ARTEFATO documentacao do fabricante sobre a mensagem de falha | base: INTUICAO, H2-H4
- P-01-6: ARTEFATO historico de manutencao, atualizacoes e ocorrencias semelhantes (esta e outras maquinas/pacientes) | base: INTUICAO
### Decisoes
- Contencao primeiro: nao deixar a maquina tratar ate haver explicacao. Preservar evidencias (nao reiniciar/limpar logs).
- Nao adotar nenhuma causa especifica antes de evidencia.
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-1: maquina retirada de servico (D+2); ninguem repete a sequencia.
- R-01-2: operadora digitou "x" no campo de modo em vez de "e"; subiu com seta ate o campo de modo, trocou para "e", apertou Return varias vezes ate o cursor voltar a linha de comando; tela mostrava demais dados corretos e "beam ready"; apertou "B".
- R-01-3: sem registro em papel; tela sobrescrita ao reiniciar (evidencia de sessao nao recuperavel pelo console).
- R-01-4: paciente com dor e queimacao nas costas e nausea (sintoma sistemico sugere dose relevante, nao so desconforto local).
- R-01-5: manual do hospital nao explica o codigo 54 nem outros; nenhum outro documento local sobre codigos.
- R-01-6: sem chamados pendentes; visitas anteriores sem relacao com mensagens de dose.
### Hipoteses
- H1: Dose real maior que a indicada (console subestimou) | origem: INTUICAO + EVID(R-01-4 nausea/queimacao) | status: reforcada, aberta | refutaria: dosimetria/estimativa clinica compativel com dose baixa | teste: avaliar dose no paciente (exames clinicos/dosimetricos), registros internos
- H3': A correcao do campo de modo por edicao rapida (setas + varios Return) deixou o sistema de controle em estado inconsistente entre o que a tela mostra ("beam ready", dados corretos) e a configuracao real efetiva da maquina (ex.: componentes de modo nao coerentes com o modo de feixe/intensidade), seguido de entrega com feixe anomalo | origem: EVID(R-01-2) para o gatilho; mecanismo por INTUICAO (a lembranca de caso fica como PRIOR-fraca, nao adotada) | status: aberta, favorita | refutaria: outros operadores/sessoes anteriores com a mesma sequencia sem problema E verificacao de que o sistema trata a edicao de modo de forma consistente; ou hardware com falha independente | teste: perguntar a operadora quao rapido/habitual era, ao fabricante o projeto da edicao, e checar intertravamentos independentes
- H2: Falha de hardware independente | INTUICAO | aberta, rebaixada (R-01-6 sem historico) | refutaria: log/medida normal
- H4: Intertravamento contornado/ausente (maquina nao protege contra configuracao inconsistente; codigo 54 pouco documentado, operadora retomou/seguiu) | origem: EVID(R-01-5) | aberta | teste: ver intertravamentos independentes e como a operadora reagiu aos erros
- H5: dor nao relacionada | rebaixada pela nausea/queimacao e mensagem de falha
### Pedidos desta rodada
- P-02-1: operadora - velocidade/habito da edicao, o que o console mostrou nas 2 interrupcoes (numeros de dose, codigo), o que fez depois | EVID(R-01-2)
- P-02-2: FORMAL ao fabricante - significado do codigo 54, projeto da edicao de parametros, relatos de outros usuarios, prazo 3 dias | EVID(R-01-5)
- P-02-3: manutencao/engenharia clinica - intertravamentos independentes do software de controle | INTUICAO, H4
- P-02-4: ARTEFATO registros das sessoes anteriores do paciente e do uso dessa sequencia por outros operadores | H3'
- P-02-5: CONSULTA medico/fisico - estimar dose real recebida e area afetada (exames, achados, evolucao) | EVID(R-01-4), H1
- P-02-6: TESTE sem emitir feixe: com a maquina fora de servico, inspecionar o estado fisico/configuracao dos componentes de modo e do monitor de dose (sem reproduzir a sequencia) | H3'/H2
### Decisoes
- Manter maquina fora de servico. Nao repetir sequencia sem protocolo de seguranca (chefia vetou).
- Aguardar fabricante via FORMAL com espera de 3 dias.
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio D+5. Fabricante testou ~1 dia no hospital e nao reproduziu o codigo 54 (evento publico R-02-ev1); sugere causa eletrica (choque) para a queixa (R-02-ev2).
- R-02-1: operadora nao sabe dizer tempo/habito/valores. R-02-2: "Dose input 2" = dose entregue maior ou menor que a esperada; fabricante nao sabe dizer quanto. R-02-3: tecnico nao sabe sobre intertravamentos independentes. R-02-4: sem dado das sessoes anteriores. R-02-5: dor, queimacao, nausea; pele sem marca. R-02-6: sem dado do estado fisico.
### Hipoteses
- H3': gatilho = edicao do campo de modo (EVID R-01-2); mecanismo = estado inconsistente do controle | origem: EVID(R-01-2)+INTUICAO | aberta, favorita; fraca: fabricante nao reproduziu (pode ser porque nao usaram a sequencia/velocidade exata -- INTUICAO) | refutaria: reproducao fiel (mesma sequencia e velocidade de digitacao) sem anomalia | teste: reproducao controlada com fantoma e dosimetro, sem paciente
- H1: dose real maior que a indicada | EVID(R-02-2: erro de dose entregue maior ou menor + R-01-4 nausea/queimacao) | aberta, forte | teste: medir dose na reproducao; avaliacao clinica
- H6: causa eletrica (choque) como diz o fabricante | origem: EVID(evento publico R-02-ev2) | aberta, baixa: nao explica nausea nem mensagem de dose; a mensagem de dose indica discrepancia | refutaria: medidas de dose anomala; teste eletrico normal
- H4: ausencia/desconhecimento de protecoes independentes | EVID(R-02-3 nao sabe) | aberta
- H2: hardware | rebaixada (nao reproduziu; sem historico)
### Pedidos desta rodada
- P-03-1 TESTE reproducao fiel com fantoma e dosimetro | H3'/H1
- P-03-2 CONSULTA chefia/operadores: velocidade e habito de edicao de campo entre os operadores | H3'
- P-03-3 CONSULTA fabricante: o que mede "dose input 2", quantos canais, o que dispara o codigo 54, como a dose indicada no console e calculada | EVID(R-02-2)
- P-03-4 CONSULTA fabricante: como foi o teste que fizeram (sequencia, velocidade) e historia do software (reuso, remocao de protecoes de versao anterior) | H3'
- P-03-5 ACAO paciente: encaminhar a especialista em lesao por radiacao, acompanhar | EVID(R-01-4/R-02-5)
- P-03-6 FORMAL regulador e outros usuarios do modelo: eventos semelhantes | H3'/H1
### Decisoes
- Manter maquina fora de servico; nao aceitar "nao reproduziu" como exoneracao.
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio D+19 (R-03-6 custou 14 dias, regulador sem dado).
- R-03-1: reproducao com fantoma/dosimetro, velocidades variadas: sem falha, dose conforme prescrito. R-03-2: rotina local e corrigir com seta para cima + Return sem reiniciar. R-03-3: repete que "dose input 2" = dose maior ou menor que a esperada, sem saber quanto. R-03-4: fabricante nao sabe a sequencia/velocidade do proprio teste. R-03-5: paciente encaminhado; sem efeito observavel nos indicadores. R-03-6: regulador sem dado.
### Hipoteses
- H3': gatilho edicao do campo de modo. Reproducao negativa enfraquece, mas nao refuta: o teste pode nao ter atingido a janela temporal critica (correcao enquanto a maquina ainda ajusta os componentes do modo anterior, mais Return em sucessao). | origem: EVID(R-01-2,R-03-1)+INTUICAO | aberta | refutaria: reproducao na janela mais curta possivel, muitas repeticoes, sem anomalia | teste: TESTE com temporizacao agressiva e registro do estado dos componentes
- H1: dose real maior que a indicada | EVID(R-01-4,R-02-2) | aberta | refutaria: evolucao clinica benigna/exames normais | teste: acompanhamento clinico
- H6: causa eletrica (fabricante) | EVID(evento publico R-02) | aberta baixa | nao explica a mensagem de dose
- H7: falha contribuinte de comunicacao: operadora nao ouviu/ver o paciente (sem audio/video eficaz) | INTUICAO | aberta | teste: perguntar sobre sistema de monitoracao
- H4: protecoes independentes do software ausentes/desconhecidas | EVID(R-02-3) | aberta
### Pedidos desta rodada
- P-04-1 TESTE reproducao com correcao dentro da janela mais curta, muitas repeticoes
- P-04-2 CONSULTA fabricante: tempo de ajuste dos componentes de modo e verificacao do estado final ao apertar B; processamento concorrente da edicao
- P-04-3 FORMAL auditoria independente do software de controle, espera ate D+30
- P-04-4 CONSULTA medico: evolucao do paciente
- P-04-5 CONSULTA fabricante: historico de notificacoes de outros centros
- P-04-6 ARTEFATO sistema de audio/video do paciente na sala de controle
### Decisoes
- Maquina continua fora de servico. A reproducao negativa nao basta para liberar.
## Rodada 05
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio D+30.
- R-04-1: com entrada rapida surge MALFUNCTION 54 + TREATMENT PAUSE; fisico treinado reproduz a falha a vontade, operadora em parte das tentativas; tela mostra modo/energia corretos e "beam ready"; camara padrao le ~800 rads e satura, console mostra poucas UM; fabricante reproduz (instrucoes, entrada muito rapida) e mede 25.000 rads no centro do campo.
- R-04-2: ~8 s do inicio da prescricao ate "beam ready" (janela de ajuste).
- R-04-3: fabricante: revisao independente "talvez nao seja possivel".
- R-04-4: eritema pequeno (~1 cm) fora do campo prescrito 10x17 cm; dormencia/fraqueza bracos e pernas, rouquidao, dificuldade respiratoria; diagnostico mielite por radiacao.
- R-04-5: fabricante diz desconhecer acidente de sobredose. R-04-6: video desconectado; audio com defeito.
### Hipoteses
- H3'' (CAUSA PRINCIPAL): defeito de software (condicao de corrida): edicao rapida do campo de modo durante o ajuste dos componentes (~8 s) deixa a maquina em configuracao inconsistente: tela mostra modo/energia corretos e "beam ready", mas o feixe sai em configuracao de intensidade muito maior; monitor de dose satura/subestima | origem: EVID(R-04-1, R-04-2, R-01-2) | CONFIRMADA (reproduzida em medicao, dose 25.000 rads) | refutaria: n/a, ja reproduzida
- H1 confirmada: sobredose real (R-04-1 25.000 rads; R-04-4 mielite).
- H6 (choque eletrico) refutada: mecanismo e dose, nao eletrico (R-04-1, R-04-4).
- C1 contribuinte: ausencia de intertravamento independente de hardware / monitor de dose que satura sem proteger | EVID(R-02-3, R-04-1) | aberta quanto ao projeto
- C2 contribuinte: comunicacao paciente-operadora falhou (video desligado, audio defeituoso) | EVID(R-04-6) | confirmada
- C3 contribuinte: codigo de erro nao documentado; mensagem sem gravidade; operadores sem saber o que fazer | EVID(R-01-5) | confirmada
- C4 contribuinte: ausencia de registro/rastreabilidade (tela sobrescrita) e cultura de fabricante sem relatos coletados | EVID(R-01-3, R-04-5) | confirmada/parcial
### Pedidos desta rodada
- P-05-1 estado interno vs tela em falhas
- P-05-2 TESTE validacao de contramedida operacional
- P-05-3 ACAO alerta a outros centros
- P-05-4 CONSULTA outros pacientes/ocorrencias anteriores
- P-05-5 CONSULTA fabricante: intertravamentos de hardware removidos?
- P-05-6 CONSULTA servico: procedimento ao ocorrer MALFUNCTION
### Decisoes
- Maquina permanece fora de servico ate correcao validada. Depois desta rodada fechar relatorio.
## Rodada 06
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio D+31.
- R-05-1: em falha, corrente do feixe e posicao do carrossel inconsistentes com o modo digitado. R-05-2: contramedida (aguardar ajuste ou entrada do zero) -> zero falhas. R-05-3: alerta emitido, sem efeito observavel. R-05-4: maquina tratou outros pacientes no mesmo dia, sem queixas registradas; MALFUNCTION com outros numeros ate ~40/dia, P quase sempre resolve. R-05-5: linhas anteriores tem protecao em hardware que esta maquina nao tem. R-05-6: treinamento do fabricante instruiu apertar P para continuar.
### Hipoteses
- H3'' confirmada com mecanismo: falha de sequencia (software) deixa carrossel/corrente inconsistentes com o modo exibido (R-05-1); causa raiz do projeto: protecao de hardware removida, software unico barreira (R-05-5).
- C5 contribuinte: alarme rotineiro (~40/dia) e instrucao de treinamento de apertar P -> normalizacao do desvio (R-05-4, R-05-6) | confirmada
- Outros pacientes tratados no mesmo dia sem queixas: risco residual nao descartado (sobredose so ocorre na sequencia rapida; nao se sabe se outros operadores a repetiram) | aberta
### Pedidos desta rodada
- nenhum; fechamento.
### Decisoes
- Fechar com relatorio final. Maquina nao volta ao servico ate: protecao de hardware ou correcao do software validada e verificada por terceiro.
