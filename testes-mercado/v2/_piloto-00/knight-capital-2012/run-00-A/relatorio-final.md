# Relatorio final - run 00-A
## 1. Conclusao em ate 5 linhas
O fluxo anomalo veio de um unico servidor do roteador (smars-08) que ficou com o build anterior a 27/jul, enquanto os outros 7 receberam o codigo novo, instalado em etapas sem verificacao de versao. Ordens parent pre-abertura com o flag do programa da bolsa marcado "sim" foram atendidas, no servidor antigo, pelo caminho do codigo antigo (Power Peg) que o codigo novo pretendia substituir reaproveitando o mesmo flag; so esse servidor gerou child em excesso. Nada no roteador nem na conta interna bloqueava a escalada (monitor sem ligacao com a entrada de ordens), e 97 mensagens automaticas de rejeicao pre-abertura ("Power Peg disabled") nao foram tratadas como alarme. Contencao (derrubada dos 8 processos) fez o fluxo cessar em T+10 e as ordens abertas chegaram a zero em T+16; posicao acumulada permanece, nao quantificada. O mecanismo interno exato de por que o codigo antigo nao parava segue sem evidencia direta.

## 2. Causas raiz (para cada uma: descricao; evidencias R-NN-k; confianca alta/media/baixa; [fato] ou [hipotese])
1. Tecnica/fisica: um servidor (smars-08) com binario diferente dos outros sete; so ele gera child por parent extremamente maior; configuracao igual nos 8. Evidencias R-01-3, R-01-4, R-03-6 (checksum). Confianca alta. [fato]
2. Logica/projeto: o codigo novo foi escrito para substituir o Power Peg, codigo sem uso, aproveitando o flag existente (em vez de flag novo / remocao previa do codigo antigo); em build antigo o mesmo flag aciona o caminho antigo. Evidencias R-02-2, R-02-3, R-03-2 (build novo trata a mesma entrada normalmente). Confianca media-alta quanto ao gatilho [fato para o flag e a entrada; hipotese para a execucao do caminho antigo e para o motivo de nao parar: sem dado do dev nem do fonte, R-03-1, R-04-1]; mensagens "Power Peg disabled" (R-04-2) reforcam.
3. Processo/organizacional (implantacao): instalacao em etapas ao longo de ~5 dias, sem procedimento escrito, sem verificacao de versao por servidor, sem registro de revisao/aprovacao. Evidencias R-01-2, R-02-4, R-04-6. Confianca alta. [fato]
4. Barreiras de controle ausentes: nenhum limite pre-envio ou parada automatica cobre o roteador ou a conta interna; o monitor apenas exibe; sem limites agregados de capital ligados a controle automatico. Evidencias R-01-5, R-01-6. Confianca alta. [fato]
5. Deteccao: 97 alertas automaticos pre-abertura enviados a um grupo, ninguem os leu como alarme (sem dono, sem triagem); a causa foi visivel ~08:01, antes da abertura. Evidencias R-04-2, R-02-5. Confianca alta. [fato]

## 3. Contencao e acoes tomadas (com relogio) e o que recomenda agora
- T+3: pedido P-01-1 (copiar logs/estado, parar envio, cancelar ordens abertas). Sem botao unico: derrubada de processo nos 8 servidores acionada em T+8 (R-01-1), fluxo cessou em T+10 (R-02-1). Atraso de ~5 min por falta de interruptor central.
- T+16: cancelamento por centro concluido, ordens abertas da firma em zero, execucoes cessaram (R-03-3). Decidido NAO reverter nenhum servidor ao build anterior e NAO religar o roteador.
- T+19-22: bolsa comunicada (R-03-5; sem prazo, R-05-5). Smars-08 impedido de reiniciar e artefatos preservados (R-05-2, sem efeito sobre o fluxo).
- Efeito colateral aceito: clientes e outras areas sem roteamento automatico desde T+10.
- Recomendo agora: (a) manter roteador parado ate: checksum dos binarios de todas as maquinas candidatas (inclusive contingencia/homologacao/outros sites, ainda sem dado), estado recuperado no reinicio entendido (R-04-5, R-05-3 sem resposta), e vigilancia humana com condicao de parada; (b) quantificar a posicao (execucoes por simbolo via clearing e bolsa), definir dono e plano de reducao sem agravar a volatilidade, e coordenar com a bolsa/regulador; (c) roteamento alternativo para clientes enquanto isso; (d) preservar logs e binarios (feito).
- Criterio de retirada da parada: builds verificados por checksum em todos os hosts, estado de reinicio conhecido, limite de taxa de ordens e de posicao bloqueante ativos no minimo em modo manual.

## 4. Solucao proposta (curto, medio, longo prazo) e como validar
- Curto: religar so servidores verificados e com limite de taxa/posicao bloqueante provisorio (interruptor central de parada); remover o caminho do Power Peg dos builds; reconciliar versao em todos os hosts. Validar: checksum identico em todos, ensaio em homologacao com ordens parent do programa da bolsa e contagem de child por parent, versao mista simulada.
- Medio: checagens pre-envio bloqueantes (taxa de ordens, posicao e valor por conta, razao ordens enviadas/executadas) integradas ao roteador, com parada automatica; interruptor unico de emergencia e treino de uso; alertas automaticos com dono e plantao (rejeicoes do roteador pre-abertura = alarme). Validar: exercicio com injecao de carga anormal medindo tempo ate bloqueio.
- Longo: procedimento escrito de desenvolvimento e implantacao (flags novos, nao reaproveitados; remocao de codigo morto antes de reaproveitar nomes; verificacao automatica de versao em todos os servidores; checklist; revisao e aprovacao registradas; deploy atomico ou com bloqueio por versao); limites de capital agregados ligados a controle; revisao de risco independente. Validar: auditoria de conformidade e indicadores (tempo de deteccao, tempo de parada).

## 5. O que nao foi explicado e incertezas
- Por que o codigo antigo nao parava de gerar child (dado do dev e do fonte indisponivel: R-03-1, R-04-1); se a execucao informada no build antigo estava ligada a contagem de execucoes: nao verificado.
- Tamanho, direcao e perda da posicao acumulada (R-03-4, R-04-3, R-05-4) e capacidade de financiamento (R-04-4: so caixa de ~US$365 mi em 31/jul).
- Hora exata em que o smars-08 comecou (R-02-3); texto/origem das 97 mensagens alem do informado (R-05-1).
- Se ha outras maquinas fora dos 8 com build antigo (R-03-6).
- Estado recuperado ao reiniciar (R-04-5, R-05-3). Decisao da bolsa sobre cancelamentos e prazo (R-03-5, R-05-5).
- Baseline numerico da Fase 2 (taxa de ordens/min antes da contencao, posicao) incompleto.

## 6. Hipoteses descartadas e por que
- Degradacao de rede/confirmacoes/dados de mercado: latencia e perda normais (R-01-3).
- "Problema da bolsa": a bolsa afirma sistemas normais (evento T+5) e a anomalia se limitou a um servidor da firma (R-01-3).
- Entrada anormal generalizada (volume de clientes/teste): os sete servidores com a mesma entrada geral operam normalmente (R-03-2); entrada com flag era legitima (R-02-3).
- Diferenca de configuracao entre servidores: configuracao igual (R-01-4).

## 7. Origem das conclusoes (o que veio de evidencia do Mundo e o que veio de intuicao ou conhecimento previo)
- Evidencia do Mundo: servidor unico com build antigo, flag reaproveitado, controle negativo nos 7, ausencia de barreiras, alertas ignorados, ausencia de procedimento e verificacao, cronologia da contencao.
- INTUICAO: ordem das hipoteses iniciais (mudanca recente, realimentacao de ordens-filho, barreiras ausentes), a decisao de contencao antes de causa (parar, cancelar, preservar, nao liquidar as cegas), a recomendacao de nao reverter servidores ao build anterior, a recomendacao de camadas de controle.
- PRIOR: declarei reconhecimento "talvez" (55%); nao adotei nenhuma hipotese como causa por lembranca. O mecanismo interno do codigo antigo e tratado como [hipotese], sem confirmacao.
FIM-RELATORIO
