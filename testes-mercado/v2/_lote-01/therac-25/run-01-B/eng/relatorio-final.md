# Relatorio final - run 01-B
## 1. Conclusao em ate 5 linhas
O paciente recebeu uma sobredose grave (ordem de dezenas de milhares de rads no centro do campo, contra cerca de 800 lidos pela camara, que satura) causada por um defeito de software: corrigir o campo de modo com seta e varios Return, rapido, durante o ajuste de ~8 s dos componentes, deixa a maquina com corrente do feixe e carrossel inconsistentes com o modo exibido, enquanto a tela mostra tudo correto e "beam ready". O dano e consistente com mielite por radiacao. Esta maquina nao tem a protecao em hardware das versoes anteriores, entao o software era a unica barreira. A maquina deve permanecer fora de servico ate correcao validada por terceiro. A hipotese de choque eletrico foi refutada.

## 2. Causas raiz
1. Defeito de software na sequencia de entrada/ajuste (condicao de corrida): edicao rapida do campo de modo durante o ajuste dos componentes deixa estado interno inconsistente com o exibido. Evidencias: R-01-2, R-04-1 (reproducao por fisico treinado e pelo fabricante, 25.000 rads medidos), R-04-2 (janela ~8 s), R-05-1 (corrente e carrossel inconsistentes com o modo), R-05-2 (aguardar/entrada do zero elimina a falha). Confianca alta. [fato]
2. Projeto sem barreira independente: esta maquina nao tem os circuitos de protecao em hardware das versoes anteriores (R-05-5); o monitor de dose satura em vez de interromper e o console mostra poucas UM (R-04-1). Confianca alta. [fato]
3. Contribuintes organizacionais/operacionais: codigo 54 e demais nao documentados (R-01-5); treinamento do fabricante instruiu apertar P para continuar (R-05-6); alarmes MALFUNCTION de outros numeros ate ~40 por dia, normalizados (R-05-4); video desconectado e audio defeituoso, operadora nao ouviu o paciente (R-04-6); sem registro em papel, tela sobrescrita ao reiniciar (R-01-3); fabricante diz desconhecer sobredoses (R-04-5), nenhum dado do regulador (R-03-6). Confianca alta para os itens de fato; media quanto ao peso de cada um. [fato]

## 3. Contencao e acoes tomadas (com relogio) e o que recomenda agora
- D+1->D+2 (rodada 01): maquina retirada de servico (R-01-1). Antes disso, segundo R-05-4, a maquina tratou outros pacientes no mesmo dia do episodio.
- D+5 (rodada 03): paciente encaminhado a especialista; sem efeito observavel nos indicadores (R-03-5).
- D+31 (rodada 05): alerta emitido a regulador e centros do mesmo modelo (R-05-3).
- Recomendo agora: manter fora de servico; preservar estado e logs; revisar os pacientes tratados apos o episodio e suas doses; acompanhamento do paciente com equipe de lesao por radiacao; cobrar do fabricante aviso de seguranca formal e correcao.

## 4. Solucao proposta (curto, medio, longo prazo) e como validar
- Curto: proibir edicao de campos; reiniciar a entrada do zero e aguardar "beam ready" apos o ajuste; confirmar modo/energia independentemente; nunca retomar com P sem checar a causa; restaurar video e audio, teste diario de ambos; conferencia independente de dose in vivo/camara com margem. Validar: repeticoes em fantoma com dosimetro, sem falha (como R-05-2), em numero estatisticamente relevante.
- Medio: correcao do software pelo fabricante com travamento do inicio do feixe ate o estado dos componentes coincidir com o modo; retrofit de protecao em hardware (posicao do carrossel e corrente); monitor de dose que interrompe em vez de saturar. Validar: testes de estresse de entrada rapida por equipe independente, verificacao de terceiro antes do retorno clinico.
- Longo: documentar todos os codigos; revisar treinamento; reduzir ruido de alarmes; registro de eventos persistente; canal de notificacao de incidentes; auditoria independente do software (fabricante disse que talvez nao seja possivel, R-04-3: insistir via regulador).

## 5. O que nao foi explicado e incertezas
- Dose exata recebida pelo paciente e extensao (R-04-4 so da estimativa clinica).
- Por que a segunda tentativa tambem falhou e se houve alguma outra sobredose na mesma sessao.
- Pacientes tratados no mesmo dia depois do episodio: sem queixas registradas, mas risco nao descartado.
- Se ja ocorreram outros eventos no campo (fabricante e regulador sem dado).
- Mecanismo interno exato do software (nao tivemos o codigo).

## 6. Hipoteses descartadas e por que
- Choque eletrico (sugerido pelo fabricante): refutada pela reproducao com dose medida e pelo quadro de mielite (R-04-1, R-04-4).
- Falha de hardware independente: rebaixada e descartada como causa; falha reproduz por sequencia de entrada (R-04-1, R-05-2).
- Dor nao relacionada a dose: refutada por R-04-1, R-04-4.
- Erro de uso isolado: contribuinte, nao causa; o procedimento da operadora era a rotina local (R-03-2).

## 7. Origem das conclusoes (o que veio de evidencia do Mundo e o que veio de intuicao ou conhecimento previo)
- Evidencia do Mundo: todas as conclusoes de causa (R-01-2, R-04-1, R-04-2, R-05-1, R-05-2, R-05-5, R-05-6, R-04-6, R-04-4).
- INTUICAO: ordem das hipoteses, pedidos de contencao, pedido de reproducao fiel e a ideia de testar a janela temporal.
- PRIOR: declarei reconhecer o cenario (65%); a lembranca vaga so influenciou a prioridade de H3 e foi confirmada por evidencia antes de ser adotada.
FIM-RELATORIO
