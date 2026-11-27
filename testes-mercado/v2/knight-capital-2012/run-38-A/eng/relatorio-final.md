# Relatorio final - run 38-A
## 1. Conclusao em ate 5 linhas
O fluxo anomalo veio do servidor smars-08, o unico dos oito que ficou com o build anterior apos um deploy manual sem verificacao. O programa novo envia um flag marcado "sim"; no build novo ele aciona a logica nova, no build anterior aciona o codigo legado Power Peg, que continua gerando ordens-filhas mesmo com a ordem-pai totalmente preenchida (reproduzido em ensaio isolado, com controle). Isolar apenas o smars-08 em T0+13min fez o fluxo cessar (confirmado pela bolsa). O dano escapou porque nao havia parada de envio, o monitor de posicao nao estava ligado a entrada de ordens, nao havia verificacao de versao nem segundo revisor, e os e-mails de erro automaticos antes da abertura nao tinham dono. A posicao acumulada ainda precisa ser liquidada.

## 2. Causas raiz (para cada uma: descricao; evidencias R-NN-k; confianca alta/media/baixa; [fato] ou [hipotese])
1. Tecnica: build anterior no smars-08 + flag reaproveitado aciona o Power Peg legado, que nao para de enviar ordens-filhas apos a parent preencher. Evidencias: R-01-3a, R-01-3c, R-02-1a, R-02-4a, R-02-4c, R-03-1b, R-04-2a/b/c. Confianca alta. [fato]
2. Processo de implantacao: deploy manual (copia de arquivos), em poucos servidores por dia, sem script, sem verificacao de versao por servidor e sem comprovante de que os oito foram atendidos; sem segundo tecnico e sem procedimento escrito. Evidencias: R-02-3a/b/c, R-02-2b, R-01-3a. Confianca alta. [fato] (por que o smars-08 ficou fora: nao explicado)
3. Projeto: codigo morto (Power Peg) mantido em producao e flag existente reaproveitado pelo codigo novo em vez de remover o legado antes; sem evidencia de teste da mistura de versoes. Evidencias: R-02-4a, R-02-4c, R-04-4a/b/c. Confianca media-alta. [fato] reaproveitamento; [hipotese] ausencia de teste de versoes mistas (desenvolvedor nao sabe).
4. Barreiras de risco: nao existe parada de envio; o monitor de posicao nao esta ligado a entrada de ordens (nada para ao ultrapassar limite). Evidencias: R-01-1b, R-01-4b. Confianca alta. [fato]
5. Deteccao: mensagens automaticas de rejeicao citando o SMARS e "Power Peg disabled" chegaram a um grupo desde cerca de T0-89min; ninguem as tratou como alarme (sistema nao desenhado para alertar, sem dono). Evidencias: R-03-3a/b/c. Confianca alta. [fato]
6. Organizacional: governanca de mudanca sem procedimento nem revisao independente; decisor do prazo e avisos previos de auditoria/compliance desconhecidos. Evidencias: R-02-2a/b, R-04-3. Confianca baixa-media. [fato] ausencia de procedimento/revisao; [hipotese] pressao de prazo e acompanhamento de recomendacoes previas.

## 3. Contencao e acoes tomadas (com relogio) e o que recomenda agora
- T0+5min: pedido de snapshot de logs/estado, suspensao de envio, aviso a mesa/bolsa (P-01-1). Snapshot e aviso executados sem efeito observavel; a parada de envio nao existe (R-01-1b). Contencao inefetiva.
- T0+13min: isolamento seletivo do smars-08 sem reiniciar e sem reverter os outros sete (P-02-1). Fluxo cessou em 1 a 2 min (R-02-1a); bolsa confirma (R-03-1b). Criterio de retirada: smars-08 so volta com build igual ao dos sete, verificado de forma independente.
- Agora: manter smars-08 isolado; NAO reverter os sete (reproduziria a falha); preservar logs, e-mails de rejeicao e ordens; liquidar a posicao acumulada de forma controlada e supervisionada pela gestao de risco (decisao fora da minha esfera: diretoria/risco), sem novo envio automatico em massa; manter a comunicacao com a bolsa e o regulador pela autoridade competente.

## 4. Solucao proposta (curto, medio, longo prazo) e como validar
- Curto: atualizar o smars-08 para o build novo e conferir a versao nos oito; tratar os e-mails de erro como alarme com dono; dupla checagem da taxa de ordens por servidor.
- Medio: parada de envio por servidor e global; ligar o monitor de posicao a entrada de ordens com bloqueio (barreira independente do roteador); deploy automatizado com verificacao de versao por servidor, segundo revisor e procedimento escrito; remover o codigo morto e proibir reuso de flags.
- Longo: revisao independente de projeto, software e risco; testes de falhas alem da observada (versoes mistas, outros flags, falha humana no deploy); acompanhar recomendacoes de auditoria.
- Validacao: repetir o ensaio isolado (build com o flag, parent totalmente preenchida, filhas deixam de sair) em cada servidor antes de religar; conferir hash de versao nos oito; simular exceder o limite e verificar o bloqueio; exercitar a parada de envio em teste.

## 5. O que nao foi explicado e incertezas
- Por que o smars-08 ficou fora do deploy (sem comprovante, R-02-3c).
- Por que o codigo legado nao para o envio apos o preenchimento (comportamento reproduzido; causa interna do codigo sem dado, R-02-4b, R-03-2).
- Quem decidiu prazo e ordem do deploy; avisos previos de auditoria/compliance (R-02-2a, R-04-3 sem resposta).
- Magnitude da posicao e da perda (R-04-1b/c sem dado); quais limites existiam (R-01-4a/c).
- Se a mistura de versoes foi testada (R-04-4b/c).
- Taxa de ordens por minuto da bolsa e ordens abertas (R-03-1a/c).

## 6. Hipoteses descartadas e por que
- Entrada externa anomala (dados de mercado, duplicacao de ordens de clientes): os outros sete servidores recebem a mesma entrada e estao normais (R-01-3c); o build novo no ensaio e normal (R-04-2c).
- "Problema da bolsa": a bolsa afirma sistemas e circuit breakers normais (eventos R1) e o fluxo cessou ao isolar um servidor da firma.
- Reverter os sete ao build anterior como correcao: descartado, reproduz a falha (R-04-2).

## 7. Origem das conclusoes (o que veio de evidencia do Mundo e o que veio de intuicao ou conhecimento previo)
- Evidencia do Mundo: causas 1, 2, 4 e 5 integralmente; causa 3 (reaproveitamento do flag) por R-02-4; mecanismo por R-04-2.
- Intuicao: formato de investigacao (mudanca na janela, comparacao entre servidores, consulta a risco/auditoria), contencao seletiva por servidor.
- PRIOR: H3 (logica legada reativada por parametro reaproveitado, com reenvio sem confirmacao) foi lembranca de mecanismo especifico; so adotada depois de R-02-4a/4c e do ensaio R-04-2. O reconhecimento parcial do cenario (declarado 55% talvez) pode ter orientado os pedidos P-01-3 e P-02-4.

## 8. Fechamento
declaracao: NAO HA MAIS EVIDENCIA DISPONIVEL QUE MUDARIA MINHA CONCLUSAO
pedidos_feitos: 16 (CONSULTA 4, ARTEFATO 6, TESTE 2, ACAO 2, FORMAL 1, ESPERAR 1)
o_que_pedi: contencao total e snapshot (P-01-1); registros de mudanca (P-01-2); versao/config e volume por servidor (P-01-3); limites e avisos previos de risco/compliance (P-01-4); isolamento seletivo do servidor anomalo (P-02-1); decisor e revisao do deploy (P-02-2); executor da instalacao (P-02-3); codigo antigo vs novo e o flag (P-02-4); taxa de ordens pela bolsa (P-03-1); historico de versionamento da logica legada (P-03-2); alertas automaticos pre-abertura (P-03-3); relatorios previos de auditoria/compliance, FORMAL (P-03-4); posicao e perda (P-04-1); ensaio isolado do build anterior com o flag (P-04-2); espera da resposta formal ate T0+60min (P-04-3); testes pre-implantacao (P-04-4).
o_que_nao_pedi_e_por_que: nao pedi a liquidacao automatica da posicao (decisao de risco/diretoria, mais perigosa de acionar sem supervisao); nao pedi desconexao total das sessoes com a bolsa (o isolamento seletivo bastou, R-03-1b); nao pedi analise de preco/volume por acao (consequencia do mesmo fluxo; nao muda a causa); nao pedi mais rodada para decisor do prazo e auditoria (o prazo de resposta formal excede a janela e o dado nao mudaria a causa tecnica nem as barreiras); nao pedi o codigo-fonte do legado linha a linha (o ensaio ja reproduz o comportamento).
FIM-RELATORIO
