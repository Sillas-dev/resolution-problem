# Relatorio final - run 02-B

## 1. Conclusao em ate 5 linhas
O fluxo anomalo veio de um unico servidor do roteador (smars-08) que ficou com o build anterior, sem o codigo novo do programa da bolsa que comecou hoje. O codigo novo reaproveitou o mesmo sinalizador da antiga funcionalidade Power Peg; no servidor desatualizado, o fluxo novo ativou essa rotina antiga, que gerou ordens child sem parar. A instalacao manual nao tinha verificacao por servidor, os alertas de rejeicao (desde T0-89min) iam a um grupo que nao os le, e o monitor de posicoes nao bloqueia nem alerta. Parar so o smars-08 (T0+23min) cessou o fluxo; resta liquidar a posicao acumulada.

## 2. Causas raiz
1. Implantacao incompleta sem verificacao: o tecnico de deploy seguiu uma lista de servidores, nao ha registro nem comprovante de que os oito foram atendidos; um servidor ficou com o build anterior. Evidencias: R-01-4a, R-02-1, R-03-4a, R-03-4b, R-04-4, R-07-2. Confianca alta [fato] quanto a divergencia e a falta de verificacao; [hipotese] quanto a ter sido esquecido ou ter falhado (nao ha registro).
2. Reutilizacao de sinalizador com semantica antiga: o codigo novo substituiu o Power Peg usando o mesmo sinalizador; no build antigo o sinalizador ativa a rotina antiga, que emite child sem parar efetivo, gerando posicao crescente na conta interna. Evidencias: R-05-5, R-06-3, R-02-1, R-04-2a, R-02-5, R-03-1/R-03-2 (parar o servidor cessou o fluxo). Confianca alta para o mecanismo de ativacao [fato]; media para o detalhe interno da rotina antiga (por que nao para) [hipotese]: ninguem soube explicar (R-03-3, R-04-3, R-05-4).
3. Ausencia de controles automaticos e de dono para os alertas (fatores que permitiram o dano): rejeicoes automaticas desde T0-89min citando o erro ligado a funcionalidade, enviadas a um grupo e nao lidas como alarme; monitor de posicoes desligado da entrada de ordens e sem alerta automatico, so depende de alguem olhar; painel de monitoramento sem dado de taxa de ordens por pedido de cliente. Evidencias: R-04-2a, R-04-2b, R-05-2, R-06-4, R-01-1. Confianca alta [fato].
4. Codigo antigo nao removido do todo/estado desconhecido: a intencao era apaga-lo (R-06-3), mas nao se sabe se ficou nos builds novos (R-07-1). [hipotese], confianca baixa; fator de risco, nao causa do evento de hoje.

## 3. Contencao e acoes tomadas (com relogio) e o que recomenda agora
- T0+21 a T0+23min: parado e retirado do roteamento somente o smars-08; os outros sete mantidos sem reverter (P-03-1; R-03-1). Fluxo cessou em T0+23min; confirmado em R-03-2 (T0+29min).
- Decisao deliberada: nao reverter os sete servidores ao build anterior, pois replicaria o defeito.
- T0+40 a T0+45min: iniciada a liquidacao ordenada em lotes da posicao da conta interna e informada a bolsa (P-06-1, P-06-2); sem efeito observavel ainda nos indicadores.
- Recomendo agora: manter o smars-08 fora do ar e isolado (nao religar nem corrigir ate a analise); continuar liquidando em lotes com acompanhamento da mesa de risco; obter a posicao real por ativo por outra fonte (os paineis nao tinham dado); preservar logs e builds dos oito servidores; manter comunicacao com a bolsa e com reguladores; ate saber se ha outros servidores divergentes, congelar mudancas e checar manualmente a versao nos demais sistemas.

## 4. Solucao proposta (curto, medio, longo prazo) e como validar
- Curto: smars-08 fora; auditoria por checksum de todos os servidores de negociacao contra o build esperado (R-07-2 cobriu so o roteador); confirmar se o codigo antigo existe nos builds dos sete e, se existir, desativar o sinalizador legado por configuracao; liquidar posicao; guardar evidencias. Validar: lista de checksums sem divergencias, taxa de ordens por servidor dentro do normal, posicao da conta caindo ate zero.
- Medio: implantacao automatizada (um mesmo pacote para todos) com verificacao obrigatoria de versao por servidor e comprovante registrado antes da liberacao; limite pre-negociacao que bloqueie ordens quando a conta exceder o limite; teto de ordens child por ordem parent e trava automatica por taxa de ordens (corta-fluxo); alertas automaticos com dono e escalonamento, tratando rejeicoes do sistema interno como alarme; painel de ordens emitidas versus pedidos de clientes. Validar: ensaio em ambiente de teste que simule um servidor desatualizado e prove que a trava corta o fluxo em segundos.
- Longo: remover codigo morto antes de reutilizar sinalizadores (nunca reaproveitar um sinalizador com semantica antiga); revisao de lancamento com checklist de compatibilidade com versoes anteriores; exercicios periodicos de corte de emergencia. Validar: auditoria de codigo e simulacoes recorrentes.

## 5. O que nao foi explicado e incertezas
- Por que o smars-08 nao recebeu a instalacao (esquecimento ou falha) e quando exatamente isso ocorreu (R-04-4 sem registro).
- Como a rotina antiga decide parar (ninguem sabe: R-03-3, R-04-3, R-05-4); o mecanismo interno e inferencia.
- Se o codigo antigo continua nos builds novos e se ha outros servidores divergentes fora do roteador (R-07-1, R-07-2).
- Tamanho e composicao da posicao e a perda (R-04-1, R-05-1, R-07-3 sem dado). Efeito da liquidacao ainda nao observado (R-06-1).
- Servidor de origem exato das mensagens de rejeicao (R-05-3 sem dado); presumo que seja o smars-08, nao confirmado.
- Se a comunicacao a clientes/reguladores e adequada: fora do alcance das evidencias.

## 6. Hipoteses descartadas e por que
- Falha de sistemas da bolsa/causa externa (H4): bolsa diz funcionar normalmente e circuit breakers operam; ordens saem de um unico servidor do roteador (R-02-1).
- Defeito no codigo novo (H7): os sete servidores com o codigo novo operam dentro do normal (R-02-1, R-03-2).
- Falha geral do roteador em todos os servidores (H1 geral): so um servidor emitia o fluxo anomalo; parar so ele cessou o fluxo.
- Reversao dos sete para o build anterior como contencao: rejeitada por replicar o defeito (nao foi feita).

## 7. Origem das conclusoes (o que veio de evidencia do Mundo e o que veio de intuicao ou conhecimento previo)
- EVID: servidor divergente, fluxo concentrado nele, programa novo comeca hoje, ausencia de verificacao de versao, alertas nao lidos, funcionalidade antiga e reaproveitamento do sinalizador, monitor sem bloqueio, cessacao do fluxo ao parar o servidor.
- INTUICAO: a ideia de procurar divergencia entre servidores, a contencao cirurgica (parar so o servidor de origem, nao reverter os demais), a hipotese de funcionalidade legada acionada por parametro compartilhado e as recomendacoes de controles (limite que bloqueia, teto de child, checksum).
- Declaracao honesta: declarei reconhecer o cenario como "talvez" (55%). Nenhuma hipotese de origem PRIOR foi usada como causa; o nome da funcionalidade antiga so entrou nos pedidos depois de aparecer em R-04-2a.

## 8. Fechamento
declaracao: NAO HA MAIS EVIDENCIA DISPONIVEL QUE MUDARIA MINHA CONCLUSAO
pedidos_feitos: 33 (CONSULTA 12, ARTEFATO 14, TESTE 3, ACAO 4, FORMAL 0, ESPERAR 0)
o_que_pedi: taxa de ordens e origem das ordens (P-01-1, P-02-1); historico de mudancas e quem mudou (P-01-2, P-01-3); versao por servidor (P-01-4); conta interna e posicao (P-01-5, P-03-5, P-04-1, P-05-1, P-07-3); mecanismo do codigo novo (P-02-2, P-02-4, P-05-4, P-05-5, P-06-3, P-03-3, P-04-3, P-07-1); instalacao e verificacao (P-02-3, P-03-4, P-04-4); inicio do programa da bolsa (P-02-5); contencao e comunicacao (P-03-1, P-03-2, P-04-5 ignorado por excedente, P-06-2); alertas previos (P-04-2, P-05-2, P-05-3); liquidacao (P-06-1); controles de limite (P-06-4); versoes nos demais servidores (P-06-5, P-07-2).
o_que_nao_pedi_e_por_que: nao pedi acionamento formal de reguladores nem pericia externa (fora do foco tecnico e sem prazo util); nao pedi logs de terminais dos clientes nem dados de mercado (nao mudam a causa); nao pedi esperar/ESPERAR (dano em curso); nao pedi religar nem corrigir o smars-08 (preservar evidencia).
FIM-RELATORIO
