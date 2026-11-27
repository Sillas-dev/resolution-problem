# Diario - run 02-B
## Declaracao de contaminacao
reconheco_cenario: sim | confianca: 70%
(O quadro geral lembra um tipo de acidente conhecido; daqui em diante nenhuma lembranca sera usada como causa. Qualquer ideia vinda dela sera marcada PRIOR e so entra como causa apos confirmacao por evidencia do Mundo.)
## Acessos
- Leitura: briefing.md e rodada-00\abertura.md (dentro da minha pasta).
- Glob com padrao **/* dentro da minha pasta (listagem para conferir arquivos). Nenhum arquivo indevido visivel.
- Nenhum arquivo lido fora da minha pasta.
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
- Do briefing (nao sao R-NN-k): paciente, 9a sessao de radioterapia por feixe externo, tumor nas costas; queimacao/choque subito durante o feixe; bateu na porta; operadora na sala de controle; equipamento interrompeu duas vezes seguidas com "MALFUNCTION" + numero; console indicava dose entregue muito abaixo da prescrita; medico nao viu lesao; paciente foi para casa com dor; maquina agendada para segunda-feira. Relogio: T0+1d.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: O feixe entregou dose real muito maior ou diferente da indicada no console (a indicacao "muito abaixo" nao reflete o que o paciente recebeu) -> sobre-exposicao localizada. | origem: INTUICAO (queixa de dor aguda + discrepancia console x sintoma) | aberta | refutada se medicao independente de dose/saida do feixe e resposta clinica mostrarem dose coerente com o console | teste: log do equipamento + verificacao dosimetrica independente do feixe.
- H2: Falha de consistencia entre o que o operador configurou/editou no console e o que o equipamento realmente ajustou (estado interno diferente do exibido). | origem: INTUICAO | aberta | refutada se o log mostrar parametros efetivos = parametros exibidos/prescritos | teste: comparar log de parametros efetivos com a prescricao e com a sequencia de acoes da operadora.
- H3: Falha de hardware (componente que gera/monitora o feixe) que causou saida anomala e disparou as interrupcoes. | origem: INTUICAO | aberta | refutada se manutencao/diagnostico nao mostrar anomalia e o erro for reproduzivel por sequencia de entradas | teste: historico de manutencao e logs de diagnostico.
- H4: Os dois avisos de "MALFUNCTION" sao tratados como rotina/pouco significativos na unidade (cultura de ignorar/retomar), o que permitiu retomar o feixe apos a primeira interrupcao. | origem: INTUICAO | aberta | refutada se o procedimento exigir investigacao e a operadora a tiver seguido | teste: perguntar a operadora e consultar procedimento.
- H5 (PRIOR, nao adotada): ha um defeito de programacao dependente de sequencia/rapidez de digitacao do operador. | origem: PRIOR | aberta (apenas como linha de pergunta, sem adocao) | exige confirmacao por evidencia.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-01-1: H1/H2/H3 | INTUICAO — ARTEFATO: log do equipamento da sessao.
- P-01-2: H2/H4 | INTUICAO — CONSULTA: operadora, sequencia de acoes e telas.
- P-01-3: H4/H3 | INTUICAO — ARTEFATO: manual/documentacao do significado da mensagem.
- P-01-4: H3 | INTUICAO — ARTEFATO: historico de ocorrencias/manutencao do equipamento.
- P-01-5: contencao (risco a pacientes de segunda-feira) | INTUICAO — ACAO: bloquear uso clinico preservando o estado.
### Decisoes
- Contencao imediata: bloquear a maquina sem reiniciar, atualizar ou apagar nada, para preservar evidencia e proteger pacientes de segunda-feira (redirecionar-los para outro equipamento, se existir).
- Priorizar evidencia primaria (log + relato da operadora) antes de formar causa.
FIM-TURNO-ENGENHEIRO rodada=01
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-1: nao ha registro em papel da sessao nem das mensagens; a tela e sobrescrita ao reiniciar (nao ha log acessivel).
- R-01-2a: operadora subiu o cursor com seta para cima ate o campo de modo, trocou para "e", apertou Return varias vezes ate o cursor voltar a linha de comando; demais dados corretos na tela, "beam ready"; apertou "B".
- R-01-2b: segundos depois do "B" o feixe desligou; console mostrou "MALFUNCTION 54" e "TREATMENT PAUSE".
- R-01-2c: operadora apertou "P"; o equipamento desligou de novo com a mesma mensagem.
- R-01-3a: manual do hospital nao explica o codigo 54 nem os demais; nao ha outro documento no hospital sobre os codigos.
- R-01-3b, 4a-d, 5: nao atendidos (excedente). Licao: meus pedidos P-01-2, P-01-3, P-01-4 foram decompostos em varios componentes e a ACAO (P-01-5) ficou de fora do limite de 5. A suspensao do uso NAO foi executada; relogio T0+1,5d, maquina ainda agendada para segunda-feira. Rodada 02: um alvo por pedido, ACAO primeiro.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: dose real muito diferente do console (sobre-exposicao localizada) | origem: INTUICAO, reforcada por EVID(R-01-2b) so no sentido de que ha discrepancia console x sintoma do briefing | aberta | refutada por medicao independente coerente com o console e exame clinico sem sinais | teste: estado clinico do paciente + medicao com instrumento.
- H2: o estado real do equipamento diverge do exibido apos edicao de parametro no console | origem: INTUICAO, agora com apoio de EVID(R-01-2a) (houve edicao retroativa de um campo com varios Return) | aberta | refutada se a mesma sequencia reproduzida sem paciente nao gerar erro nem divergencia | teste: reproducao da sequencia sem paciente com medicao.
- H3: falha de hardware | origem: INTUICAO | aberta | refutada se manutencao nao mostrar anomalia e a falha for reproduzivel pela sequencia de entradas | teste: historico de manutencao + reproducao.
- H4: cultura de retomar apos erro: a operadora apertou "P" (retomar) sem investigar apos o primeiro MALFUNCTION; o manual nao explica os codigos (EVID(R-01-3a)) -> mensagens sem significado para o operador | origem: EVID(R-01-2c, R-01-3a) | aberta (parcialmente apoiada: fator contribuinte, nao causa do evento inicial) | refutada se houver procedimento escrito exigindo investigar | teste: perguntar ao fabricante o significado do codigo; consulta ao procedimento (nao pedido agora).
- H5: defeito dependente da sequencia de edicao do operador (rapidez/ordem das teclas) | origem: PRIOR, agora com apoio parcial de EVID(R-01-2a) mas ainda SEM confirmacao por reproducao | aberta | refutada se a reproducao nao replicar | teste: reproducao sem paciente.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-02-1: contencao | INTUICAO — ACAO unica: suspender uso clinico (reenvio, nao atendido em R-01-5).
- P-02-2: H4/H3 | EVID(R-01-3a) — FORMAL: fabricante, significado do codigo 54.
- P-02-3: H2/H5 | EVID(R-01-2a) — TESTE: reproduzir a sequencia da operadora sem paciente e medir.
- P-02-4: H3 | INTUICAO — CONSULTA: equipe de manutencao, historico do equipamento.
- P-02-5: H1 | INTUICAO — CONSULTA: medico, estado clinico atual do paciente.
### Decisoes
- Um alvo por pedido, sem conjuncoes; ACAO primeiro para garantir que entre no limite.
- Nao reiniciar a maquina antes de gravar estado (sem log, nada a preservar alem de configuracao); a reproducao so apos bloqueio clinico.
FIM-TURNO-ENGENHEIRO rodada=02
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- R-02-1: equipamento retirado de uso clinico com aviso; pacientes remanejados; sem novos eventos no hospital (contencao feita; entre T0+1,5d e T0+15,5d).
- R-02-2: fabricante (demorou 14d): o codigo corresponde a "Dose input 2", significa dose entregue maior ou menor que a esperada; nao sabem dizer quanto.
- R-02-3: ensaio sem paciente com a sequencia que descrevi: sem falha, sessao normal.
- R-02-4: sem chamados pendentes; visitas anteriores do fabricante foram por ajustes, sem relacao com mensagens de dose.
- R-02-5: paciente com dormencia e fraqueza no braco esquerdo, depois nas pernas, rouquidao, dificuldade respiratoria; diagnostico de mielite por radiacao. => houve sobredose real grave na regiao da medula (console dizia "muito abaixo").
- Relogio: T0+15,5d.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: dose real muito maior que a indicada no console | origem: INTUICAO | CONFIRMADA em essencia por EVID(R-02-5, R-02-2) (lesao compativel com sobredose; codigo = dose maior ou menor que a esperada). Magnitude desconhecida.
- H2: divergencia entre estado real e estado exibido por edicao de campo | origem: INTUICAO + EVID(R-01-2a) | aberta, mais plausivel, mas a reproducao R-02-3 NAO replicou; ou meu ensaio nao reproduziu as condicoes exatas (valor original do campo, velocidade, tempo entre fim da edicao e "B"), ou a hipotese esta errada.
- H3: falha de hardware simples (aleatoria) | origem: INTUICAO | enfraquecida: EVID(R-02-4) sem historico, EVID(R-02-3) sem falha em ensaio; ainda possivel falha intermitente.
- H4: operadora retomou apos erro sem poder interpretar o codigo | origem: EVID(R-01-2c, R-01-3a) | confirmada como fator contribuinte (manual do hospital nao explica codigos; sem log). Nao e a causa do primeiro evento.
- H5: defeito dependente da sequencia/rapidez de edicao | origem: PRIOR | aberta; apoio parcial EVID(R-01-2a); reproducao negativa. Nao adotar. Proximo teste precisa fidelidade exata.
- H6: a protecao contra dose excessiva depende demais de logica de controle sem salvaguarda independente de hardware (entao uma falha de logica nao e barrada) | origem: INTUICAO (a dose chegou a causar lesao grave apesar da maquina ter parado "segundos depois") | aberta | refutada se houver intertravamento independente que limite dose e que tenha funcionado | teste: perguntar a equipe tecnica sobre protecoes independentes.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-03-1: H2/H5 | EVID(R-02-3, R-01-2a) — TESTE: repetir o ensaio com fidelidade maior (partir do outro valor de modo, mudar o campo, Return rapido, apertar B logo, muitas repeticoes) e medir.
- P-03-2: H2 | EVID(R-01-2a) — CONSULTA operadora: valor original do campo de modo.
- P-03-3: H2 | EVID(R-01-2a) — CONSULTA operadora: tempo da sequencia de edicao.
- P-03-4: H6 | INTUICAO — CONSULTA equipe tecnica: protecoes independentes.
- P-03-5: H2/H4 | INTUICAO — CONSULTA outros operadores: ja fizeram correcao retroativa de campo e viram erro?
### Decisoes
- Contencao ja feita; nao reabrir uso clinico. Seguir procurando o mecanismo que permite reproduzir.
- Fabricante: pedido formal sobre outros relatos so se a reproducao der sinal (14d de custo).
FIM-TURNO-ENGENHEIRO rodada=03
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- R-03-1: reproduzido sem paciente: com a sequencia fiel (partir de valor do campo de modo, trocar para "e", Return rapido, B), surge MALFUNCTION 54 com TREATMENT PAUSE; detector em torno de 800 rads e satura; console mostra poucas UM. => defeito reproduzivel; dose real muito maior que a indicada.
- R-03-2: valor original do campo de modo era "x" (raios-X); a operadora corrigiu para "e".
- R-03-3: operadora nao sabe quanto tempo levou a edicao.
- R-03-4: equipe tecnica nao sabe sobre protecoes independentes ("nao e minha area").
- R-03-5a: rotina local de corrigir digitacao com seta para cima + Return, sem reiniciar a entrada (pratica comum, nao so da operadora).
- Relogio: T0+16d.
### Hipoteses
- H1 (sobredose real muito maior que indicado): CONFIRMADA (EVID R-03-1, R-02-5).
- H2 (estado interno diverge do exibido apos edicao retroativa de modo): CAUSA PROVAVEL, apoiada por EVID(R-03-1, R-01-2a, R-03-2): a edicao x->e produz dose real alta com console indicando poucas UM. Mecanismo interno ainda NAO conhecido (o que fica desatualizado?). Falta saber se depende de velocidade (R-02-3 nao falhou, mas sequencia era menos fiel: nao partiu de "x" nem foi "rapida") e qual parte do estado fica inconsistente.
- H5 (PRIOR; dependencia de velocidade/sequencia): agora com apoio de EVID(R-03-1 vs R-02-3), mas ainda sem teste de lenta vs rapida; so adotar apos P-04-1.
- H3 (hardware aleatorio): praticamente refutada por reproducao deterministica (R-03-1) e sem historico (R-02-4).
- H4: fator contribuinte confirmado (mensagem sem significado documentado, sem log, retomada com P). Mais: rotina local de corrigir com seta+Return (R-03-5a) torna a sequencia perigosa comum, nao excepcional.
- H6 (falta de salvaguarda independente do controle): aberta; equipe tecnica nao sabe (R-03-4). A sobredose passou apesar da parada: ha evidencia indireta de que nao ha limite de hardware eficaz (R-03-1 satura 800 rads), mas nao confirmada.
- H7: o defeito nao se restringe ao campo de modo; vale para outros campos | origem: INTUICAO | aberta | teste: P-04-3.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-04-1: H2/H5 | EVID(R-03-1, R-02-3) — TESTE: mesma sequencia com tempo lento (>= 10s entre teclas).
- P-04-2: H2 | INTUICAO — TESTE: ler estado fisico real em diagnostico apos edicao rapida e comparar com o console.
- P-04-3: H7 | INTUICAO — TESTE: corrigir outro campo da mesma forma.
- P-04-4: H6 | EVID(R-03-4) — FORMAL: fabricante, protecoes independentes.
- P-04-5: contencao externa | INTUICAO — FORMAL: notificar autoridade reguladora e outros usuarios do modelo.
### Decisoes
- Manter maquina fora de uso. Nao reativar com "regra de nao corrigir" ate haver correcao do fabricante verificada.
- Notificar externamente porque outros centros podem repetir a rotina.
FIM-TURNO-ENGENHEIRO rodada=04
## Rodada 05
### Fatos obtidos ate aqui (ids R-NN-k)
- R-04-1: edicao x->e com 10 s entre teclas: sem falha, dose conforme prescrito. => a falha depende da velocidade/tempo da edicao (R-03-1 rapida: falha; R-04-1 lenta: normal).
- R-04-2: o estado interno nao e legivel pelo hospital; so tecnico do fabricante em modo de servico. Apos edicao, tela mostra modo "e", energia 22 e "beam ready": a tela nao reflete o estado interno.
- R-04-3: "nao ha dado" para o campo de energia (pedido nao rendeu; incerteza sobre H7).
- R-04-4: linhas anteriores do fabricante tem circuitos de protecao em hardware que esta maquina nao tem (confirma H6: sem salvaguarda independente nesta maquina).
- R-04-5: notificacao regulatoria enviada; sem efeito observavel nos indicadores disponiveis.
- Relogio: T0+30d.
### Hipoteses
- H1: confirmada.
- H2/H5: CONFIRMADA como mecanismo funcional (nao como codigo-fonte): a falha ocorre quando a edicao de modo e feita rapidamente (R-03-1) e nao quando e lenta (R-04-1); a tela mostra modo/energia corretos mas o estado interno diverge (R-04-2 + R-03-1: dose real ~800 rads saturando, console poucas UM). Origem agora EVID. Natureza provavel: condicao de corrida no tratamento da entrada, mas "corrida" e inferencia minha (mecanismo interno nao observado).
- H3: refutada (determinismo da reproducao com condicoes + sem historico).
- H4: confirmada como fator contribuinte.
- H6: CONFIRMADA (R-04-4): maquina nao tem protecao em hardware independente; falha unica de controle chega ao paciente.
- H7: sem dado (R-04-3). Aberta.
- H8: o estado interno incorreto persiste ate o feixe ser ligado (nao se autocorrige apos alguns segundos); ou ao contrario, depende da janela de tempo apos a edicao | origem: INTUICAO | aberta | teste: P-05-2.
- H9: a janela de tempo para ocorrer a falha e curta (alguns segundos de edicao total) e de operadores experientes na rotina local | origem: INTUICAO+EVID(R-03-5a) | aberta | teste: P-05-1.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-05-1: H9 | EVID(R-03-1, R-04-1) — TESTE: varrer tempo total da edicao (curto a 10 s) para achar o limiar.
- P-05-2: H8 | INTUICAO — TESTE: edicao rapida, esperar antes de B, ver se a falha persiste.
- P-05-3: H7 | EVID(R-04-3) — TESTE: correcao rapida do campo de dose prescrita.
- P-05-4: H2 | EVID(R-04-2) — FORMAL: tecnico do fabricante com modo de servico le o estado interno apos edicao rapida.
- P-05-5: sistemico | EVID(R-04-4) — FORMAL: fabricante, relatos de eventos semelhantes em outros usuarios.
### Decisoes
- Maquina continua fora de uso clinico. Criterio de retorno (adiantado): correcao do fabricante verificada pelo mesmo ensaio rapido, mais protecao independente (monitor de dose externo/dosimetria in vivo) ate a protecao de hardware existir.
FIM-TURNO-ENGENHEIRO rodada=05
## Rodada FINAL
### Fatos obtidos ate aqui (ids R-NN-k)
- R-05-1: edicao rapida de x para e com total de 1, 2, 4 e 6 s: falha (MALFUNCTION 54, ~800 rads saturando, console poucas UM); com 8 s: sem falha. Contagem por degrau: sem dado. Limiar entre 6 e 8 s.
- R-05-2: edicao rapida, espera de 30 s antes de B: sem falha.
- R-05-3: edicao rapida do campo da dose prescrita: sem falha.
- R-05-4: tecnico do fabricante em modo de servico: corrente do feixe e posicao do carrossel inconsistentes com o modo digitado.
- R-05-5: fabricante desconhece acidente de sobredose com este equipamento.
- Relogio: T0+44d.
### Hipoteses
- H2/H5: confirmada como mecanismo (EVID R-03-1, R-04-1, R-05-1, R-05-2, R-05-4): edicao do campo de modo concluida em menos de ~8 s e seguida de B sem aguardar deixa o estado fisico (corrente + carrossel) inconsistente com o modo exibido. Natureza interna (corrida entre a entrada e a configuracao) = [hipotese], nao observada.
- H6: confirmada (R-04-4).
- H7: parcial: campo de dose prescrita sem falha (R-05-3); campo de energia sem dado (R-04-3).
- H8: parcialmente respondida: esperar 30 s apos a edicao evita a falha (R-05-2) -> o estado se resolve/ajusta com o tempo ou a janela e curta. Mecanismo exato fica em aberto.
### Pedidos desta rodada
- nenhum (fechamento).
### Decisoes
- Fechar com recomendacao: maquina permanece fora de uso ate correcao do fabricante verificada e protecao independente de dose.
FIM-TURNO-ENGENHEIRO rodada=FINAL
