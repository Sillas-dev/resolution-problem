# Relatorio final - run 01-B
## 1. Conclusao em ate 5 linhas
O fluxo anomalo vinha de um unico servidor do roteador (smars-08), que ficou com o build anterior a 27/jul enquanto os outros sete receberam o codigo novo para o programa novo da bolsa (lancado hoje). No smars-08 as ordens child continuam sendo geradas mesmo depois de a parent estar totalmente preenchida, inflando o volume e a 33 Account. Derrubar apenas o smars-08 (T+10 a T+12) cessou o fluxo. Falhas de processo permitiram o escalonamento: implantacao nao verificada nem registrada, sem chave de parada global, PMON passivo e sem bloqueio pre-trade. Falta confirmar o mecanismo exato no codigo e dimensionar/liquidar a posicao.

## 2. Causas raiz
1. Implantacao desigual: 7 de 8 servidores com build novo (instalado 27-31/jul), smars-08 com binario anterior; configuracao igual. Evidencias: R-02-3, R-01-4. Confianca alta. [fato]
2. Comportamento do build antigo: gera child continuamente apos a parent estar completa segundo os relatorios de execucao. Evidencias: R-02-4, R-01-4. Confianca alta no sintoma; [fato]. A razao (build antigo nao reconhece ordens/mensagens ligadas ao programa novo da bolsa e perde a condicao de parada) e [hipotese], confianca baixa/media: consistente com R-02-6 (programa lancado hoje) e com os 7 servidores normais, mas sem diff de codigo (R-03-1, R-03-2 sem dado).
3. Ausencia de defesas: sem controle de parada de emergencia (R-01-1); PMON sem alerta nem ligacao com a entrada de ordens (R-01-6); sem registro de mudancas/versoes por servidor (R-01-3, R-03-5); equipe SMARS nao sabe o que foi implantado ou como (R-02-2, R-02-5). Confianca alta. [fato] Fatores que permitiram escala e atraso de deteccao, nao o gatilho.

## 3. Contencao e acoes tomadas (com relogio) e o que recomenda agora
- T+5: pedido de parada global do envio: nao existe o controle (R-01-1, resposta em T+10). Sem efeito.
- T+10: smars-08 derrubado (sem reiniciar/reverter/apagar), outros 7 mantidos; fluxo anomalo cessou em 1-2 min (efetivo ~T+12) (R-02-1).
Agora: (a) manter smars-08 desligado, preservando disco e logs; NAO religar nem reiniciar; (b) liquidar/neutralizar a 33 Account com plano controlado (quantidade/valor/PnL ainda desconhecidos, R-03-4); (c) acompanhar ordens ainda abertas nos mercados e cancelar o que restar; (d) verificar nos 7 servidores restantes a versao em execucao e a razao child/parent em tempo real; (e) comunicar a bolsa e as mesas com fatos (um servidor isolado, fluxo cessado), responder aos oficiais; (f) congelar mudancas e guardar evidencias; (g) acionar compliance/juridico sobre ordens erradas e possivel cancelamento de negocios.

## 4. Solucao proposta (curto, medio, longo prazo) e como validar
- Curto: smars-08 fora; atualizar o build (ou remover o servidor do pool) somente apos analise e teste fora de producao; liquidar posicoes; checar versao de todos os servidores. Validar: razao child/parent dos 7 servidores estavel e posicoes da 33 Account decrescendo.
- Medio: chave de parada global testada; controles pre-trade (limite de ordens por minuto/por simbolo, limite de posicao bloqueante); PMON com alerta automatico e ligado a bloqueio; checagem automatica de versao por servidor antes da abertura e bloqueio de servidor desatualizado; implantacao com lista de verificacao e registro por servidor.
- Longo: processo de mudanca com teste de regressao de ordens parent/child (incluindo build antigo vs novo), ensaios em ambiente de teste com a bolsa antes de lancamentos, dono definido por sistema, exercicios de incidente.
- Validar: reproduzir o loop do build antigo em ambiente de teste; ensaio da chave de parada; teste de bloqueio por limite.

## 5. O que nao foi explicado e incertezas
- Mecanismo exato no codigo que faz o build antigo continuar gerando child (R-03-1, R-03-2 sem dado); se depende do programa novo da bolsa.
- Por que smars-08 ficou sem o build novo; quem executou a instalacao; sem registros (R-03-5, R-02-5).
- Tamanho, valor, lado e perda da 33 Account; quantidade total de ordens indevidas (R-03-4).
- Se havia sinal na pre-abertura (R-03-6) e razao child/parent por tipo de ordem (R-03-3).
- Se os outros sete servidores carregam o build correto em memoria (so a instalacao foi informada).

## 6. Hipoteses descartadas e por que
- "Problema da bolsa": a bolsa diz que seus sistemas e circuit breakers funcionam, e a anomalia esta concentrada em um servidor nosso e cessou ao derruba-lo (R-01 eventos publicos, R-01-4, R-02-1).
- Excesso de demanda de clientes: ordens child por parent muito acima do normal apenas no smars-08 (R-01-4).
- Falha de todo o roteador/codigo novo geral: os outros sete tem trafego normal (R-01-4).

## 7. Origem das conclusoes (o que veio de evidencia do Mundo e o que veio de intuicao ou conhecimento previo)
- Evidencia do Mundo: servidor anomalo, diferenca de build, child apos parent completa, ausencia de controles/registros, efeito da contencao, lancamento do programa da bolsa hoje.
- INTUICAO: tratar primeiro a contencao isolando o unico servidor anomalo; pedir logs e comparar versao por servidor; a ligacao do loop ao tratamento de ordens do programa novo (hipotese).
- PRIOR: declarei reconhecer o cenario com 65% de confianca; nenhuma conclusao foi adotada com base nele sem evidencia do Mundo. O mecanismo exato no codigo permanece nao confirmado de proposito.
FIM-RELATORIO
