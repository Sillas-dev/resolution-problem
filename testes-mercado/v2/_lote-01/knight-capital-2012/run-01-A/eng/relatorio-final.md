# Relatorio final - run 01-A

## 1. Conclusao em ate 5 linhas
O excesso de ordens vem de um unico servidor (smars-08) que ficou com o build anterior a 27/jul, enquanto os outros sete receberam o codigo novo na implantacao manual de 27 a 31/jul. O mesmo marcador das ordens do programa da bolsa aciona a logica nova nos sete e a funcionalidade antiga (Power Peg) no smars-08, que segue gerando ordens child mesmo com a parent ja preenchida. A conta interna estourou porque nao existe nenhum controle automatico que bloqueie a entrada de ordens e as 97 rejeicoes automaticas pre-abertura ninguem leu como alarme. Contencao: smars-08 isolado sem reinicio, sete servidores normais, liquidacao ordenada em curso (T+38 min). Falta atualizar o smars-08, dimensionar o dano e implantar controles.

## 2. Causas raiz (para cada uma: descricao; evidencias R-NN-k; confianca alta/media/baixa; [fato] ou [hipotese])
1. Fisica/tecnica: implantacao incompleta; smars-08 permaneceu no build anterior a 27/jul, os outros sete no build novo. Evidencias R-02-2, R-02-3, R-01-4 (so o smars-08 e anomalo), R-03-4/R-06-4 (os sete normais). Confianca alta. [fato]
2. Logica/projeto: o marcador que acompanha as ordens do programa da bolsa foi reaproveitado; no build novo aciona a logica nova (R-04-2) e no build anterior aciona o Power Peg (R-05-1), funcao antiga que o codigo novo desabilitou (rejeicoes "Power Peg disabled", R-02-6, R-05-5). Confianca alta para o reuso do marcador. [fato]. A ligacao final (o Power Peg do build antigo e o que gera child sem parar) tem forte consistencia com R-02-4 (child continuam apos parent preenchida), mas nao houve dado direto sobre o codigo (R-03-2, R-04-4, R-05-2, R-04-3 nulos). Confianca media-alta. [hipotese]
3. Processo de implantacao: implantacao manual, copia de arquivos servidor a servidor, sem script e sem comprovante de que os oito foram atendidos nem verificacao de versao (R-03-3, R-04-1, R-05-3, R-02-5, R-01-3). Por que o smars-08 ficou fora e desconhecido. Confianca alta para a falta de verificacao [fato]; baixa para o motivo exato [hipotese].
4. Barreiras/organizacional: (a) nao ha limites de capital agregados ligados a controles automaticos que impecam a entrada de ordens (R-06-1), de modo que o limite da conta interna era so referencia; (b) os 97 e-mails de rejeicao antes da abertura foram enviados a um grupo, ninguem os leu como alarme (R-02-6); (c) codigo da funcionalidade antiga permaneceu no build e foi reaproveitado o marcador sem registro conhecido de revisao ou teste (R-03-1, R-04-4, R-06-2/3 sem dado; sem ambiente de teste identificado, R-04-3). Confianca alta para (a) e (b) [fato]; media para (c) [hipotese: ausencia de dado nao prova ausencia de revisao].

## 3. Contencao e acoes tomadas (com relogio) e o que recomenda agora
- T+5 a T+8: [contencao] sessoes com todas as bolsas derrubadas (P-01-1; R-01-1). Parou novas ordens; custo: clientes e outras areas sem roteamento; ordens ja nos livros e posicoes permaneceram.
- T+8 a T+16: [contencao] estreitada: smars-08 isolado sem reinicio, sete religados um a um (P-02-1; R-02-1). Efetividade verificada: sete normais (R-03-4, R-06-4).
- T+27: instrucao formal para nao reverter os sete (reverteria ao build com o defeito), manter smars-08 isolado e preservar logs, estado e e-mails (R-04-6).
- T+27 a T+35: liquidacao ordenada das posicoes iniciada pelos sete, ritmo limitado, excluindo ativos em pausa (R-05-6). Comunicacao externa da firma ja emitida. A bolsa decide cancelamentos apos analise de precos (R-03-6).
- Recomendo agora: manter smars-08 fora e sem reinicio ate copiar logs, estado, binario e e-mails; so religa-lo depois de instalar o build novo e verificar versao por checksum nos oito; conferir a versao de TODOS os servidores de todos os ambientes agora; continuar liquidacao sob risco com parada se o preco andar contra; apoiar a bolsa com dados para a analise de cancelamentos; critério de retirada da contencao: oito servidores com versao comprovada, teste em subconjunto com limite baixo.

## 4. Solucao proposta (curto, medio, longo prazo) e como validar
- Curto: atualizar smars-08 e verificar checksum/versao dos oito; confirmar por leitura do codigo do build anterior e por teste em ambiente isolado o que o Power Peg faz; instalar bloqueio emergencial de ordens child acima da quantidade da parent; dimensionar o saldo por ativo e concluir a liquidacao. Validacao: oito versoes iguais por checksum, razao child/parent ~normal, saldo da conta caindo.
- Medio: implantacao automatizada com verificacao de versao em todos os servidores; remover do codigo o Power Peg e outro codigo morto; nunca reaproveitar um marcador de ordem; testes de regressao com cada tipo de ordem contra build novo e antigo; controles pre-negociacao bloqueantes (limite por ordem, por ativo, por minuto, e agregado da firma) e corte automatico; alertas reais (nao e-mail de grupo) com dono e escala. Validacao: simulacao de falha (um servidor defasado) em ambiente de teste deve ser barrada; alerta deve chegar a uma pessoa em minutos.
- Longo: revisao de mudanca com lista de verificacao e plano de reversao antes de producao, interruptor de emergencia pratico e ensaiado, inventario de codigo legado, e revisao independente do desenho de controles. Validacao: exercicio periodico de incidente com tempo de detecao e de contencao medidos.

## 5. O que nao foi explicado e incertezas
- Por que o Power Peg nao para ao preencher a parent (sem dado direto do codigo).
- Por que o smars-08 ficou sem a atualizacao (lista, erro, esquecimento).
- Tamanho da posicao por ativo, valor e perda (R-03-5, R-04-5, R-05-4 sem dado), preco de saida da liquidacao e ordens ainda abertas do smars-08.
- Se existiam testes, aprovacao e plano de reversao da versao nova (R-06-2 sem dado); como o limite da conta era aplicado.
- Por que 97 rejeicoes pre-abertura se referem a ordens de teste/pre-abertura e o que elas indicam exatamente (sem detalhe R-05-5).
- Comparacao com x sem marcador no log do smars-08 e teste isolado sem dado (R-05-2, R-04-3).

## 6. Hipoteses descartadas e por que
- Origem externa (fluxo anormal de clientes ou dados de mercado): refutada como causa principal, pois 7 de 8 servidores com a mesma entrada estao normais e so um diverge (R-01-4, R-02-3, R-03-4).
- Falha geral de todo o roteador ou mudanca igual em todas as instancias: refutada pelo mesmo motivo.
- Reverter versao como solucao: descartada, pois reativaria o defeito nos sete.

## 7. Origem das conclusoes (o que veio de evidencia do Mundo e o que veio de intuicao ou conhecimento previo)
- Veio de evidencia: servidor unico defasado (R-01-4, R-02-2, R-02-3), marcador reaproveitado (R-04-2, R-05-1), implantacao manual sem comprovante (R-03-3, R-04-1, R-05-3), alertas ignorados (R-02-6), ausencia de controles bloqueantes (R-06-1), contencao eficaz (R-03-4, R-06-4).
- Veio de PRIOR (lembranca do tipo de cenario): a hipotese de implantacao parcial entre servidores (H2) e de funcionalidade antiga reativada por marcador (H4) foram levantadas antes da evidencia; so foram adotadas como causa depois de confirmadas por R-02-3 e R-04-2/R-05-1.
- Veio de INTUICAO: contencao em duas etapas, preservacao de evidencias, nao reverter, liquidacao ordenada, desenho de controles e processo.
- Hipotese nao confirmada por evidencia: o comportamento exato do Power Peg (nao parar ao preencher).
FIM-RELATORIO
