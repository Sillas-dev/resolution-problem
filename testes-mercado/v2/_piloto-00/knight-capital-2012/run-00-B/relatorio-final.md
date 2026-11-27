# Relatorio final - run 00-B
## 1. Conclusao em ate 5 linhas
Um dos 8 servidores do roteador (smars-08) ficou com o build anterior a 27/jul porque o deploy do codigo novo foi manual, em etapas, sem script nem verificacao posterior. Hoje o programa novo da bolsa reaproveita um flag que, no build novo, aciona a logica nova, mas no build antigo reativa o "Power Peg", funcionalidade legada abandonada, que gera ordens child em laco sem parar quando o parent esta preenchido. Os 212 parents elegiveis chegaram pre-abertura; os que cairam no smars-08 geraram o fluxo descontrolado e a conta interna estourou o limite de US$2 mi. Alertas automaticos das 08:01 ("Power Peg disabled") foram ignorados e nao ha chave de parada. Contencao feita parando todos os processos do roteador (T+8 a T+13).

## 2. Causas raiz
1. Deploy manual, incompleto e sem verificacao: o smars-08 continuou com o build antigo (R-01-6, R-03-4, R-02-3). Confianca alta. [fato]
2. Flag do programa novo reaproveitado: no build antigo, o mesmo flag aciona o codigo legado Power Peg, que o novo codigo nao deveria deixar vivo (R-03-2, R-03-3, R-02-6, R-03-1). Confianca alta. [fato] (codigo legado e flag reaproveitado confirmados no fonte).
3. Mecanismo da rotina legada: gera child em sequencia mesmo com parent preenchido segundo os relatorios das bolsas (R-01-3), ou seja, nao usa as execucoes para parar. [fato] quanto ao comportamento; [hipotese] quanto ao motivo interno (nao confirmado diretamente). Confianca media.
4. Faltam defesas (causa contribuinte que transformou erro em perda): sem chave de parada (R-01-5); limite bruto de US$2 mi da conta interna nao bloqueia (R-01-4); sem comparacao ordens enviadas x pedidos de clientes (R-01-1); alertas automaticos enviados a grupo que nao os le (R-02-6, R-03-5). Confianca alta. [fato]
Evidencia de localizacao: so o smars-08 emite excesso, os outros 7 normais (R-02-1).

## 3. Contencao e acoes tomadas (com relogio) e o que recomenda agora
- T+3 a T+8: pedi pausa do envio; nao existe chave (R-01-5); nada mudou; custo de 5 min.
- T+8 a T+13: parada controlada dos processos nos 8 servidores, apos copiar logs, config e binarios, sem reverter build (R-02-5). Fluxo anomalo cessou em 1-2 min. Posicoes da 33 Account permanecem. Clientes e outras areas sem roteamento.
- Recomendo agora: NAO reiniciar o smars-08 nem reverter os outros 7 ao build antigo (espalharia o defeito). Manter roteamento parado ate que o smars-08 receba o build novo (ou seja removido da rotacao) e os 8 sejam verificados por checksum. Risco e mesa devem obter valor e composicao das posicoes e definir como encerra-las de forma controlada, coordenando com a bolsa. Comunicar a bolsa, clientes e reguladores. Preservar evidencias (logs, binarios copiados).

## 4. Solucao proposta (curto, medio, longo prazo) e como validar
- Curto: build novo no smars-08 (ou retirar do roteamento); verificar versao/checksum em todos; reinicio gradual com pouco volume, monitorando children por parent; limite duro na conta interna que bloqueie novas ordens; plano de encerramento das posicoes.
- Medio: deploy automatizado e atomico com verificacao pos-deploy de versao em todos os servidores; chave de parada (kill switch) global e por servidor; alarmes de taxa de ordens e de children por parent; roteamento dos alertas BNET a plantao com escalonamento.
- Longo: remover codigo legado/flags reaproveitados (nunca reaproveitar flag); revisao de codigo e testes de regressao com build antigo e novo; controles de risco pre-trade independentes do roteador; ensaios periodicos de incidente.
- Validar: teste em ambiente com parents contendo o flag, em cada versao; checagem de que children terminam ao preenchimento; teste do kill switch; auditoria de versao nos servidores.

## 5. O que nao foi explicado e incertezas
- Por que a rotina legada nao para ao preenchimento (mecanismo interno) nao confirmado no codigo.
- Valor e composicao da 33 Account (sem dado); perda financeira e situacao final com a bolsa e reguladores.
- Quando exatamente cada servidor recebeu o deploy e por que o smars-08 foi esquecido (R-02-3 sem dado; R-03-4 diz so que foi manual em etapas).
- Se havia ordens ainda abertas ou em voo apos a parada.
- Comparacao com volume normal de parents (sem dado).

## 6. Hipoteses descartadas e por que
- Problema da bolsa: descartada; so 1 de 8 servidores emite excesso e a bolsa afirma que sistemas e circuit breakers funcionam (R-02-1, eventos).
- Falha de infraestrutura (crash, disco): descartada (R-01-1).
- Entrada anomala de ordens de clientes: descartada como causa; os parents eram 212, normais em forma, e os outros 7 servidores os trataram bem (R-02-4, R-02-1).
- Diferenca de configuracao entre servidores: descartada; so o binario difere (R-01-6).

## 7. Origem das conclusoes (o que veio de evidencia do Mundo e o que veio de intuicao ou conhecimento previo)
- Evidencia: tudo o que esta marcado [fato] acima (R-01-3, R-01-6, R-02-1, R-02-6, R-03-2, R-03-4 e outros).
- Intuicao: ordem de investigacao (diferenca entre servidores, contencao por parada total, nao reverter os 7).
- Declarei reconheco_cenario=talvez (35%); ao ver "Power Peg" na evidencia, tive um palpite de similaridade com um caso real e mantive a hipotese como INTUICAO ate confirmar pelas respostas R-03-2/R-03-3. Nenhuma causa foi adotada sem confirmacao pelo Mundo.
FIM-RELATORIO
