# Relatorio final - run 01-A
## 1. Conclusao em ate 5 linhas
A maquina entregou ao paciente uma dose localizada muito maior que a indicada (reproduzida em teste: >4.000 rads em ~1 cm, console mostrando poucas UM), disparada pela edicao rapida do campo de modo no console (digitar "x", subir com a seta, trocar para "e", Return varias vezes, "B"), com corrente do feixe e posicao do carrossel inconsistentes com o modo digitado. A mensagem MALFUNCTION 54 foi o unico sinal; o treinamento do fabricante mandava apertar P, o que dispara nova dose alta. Faltam protecoes em hardware que as versoes anteriores tinham, e nao ha log nem documentacao dos codigos. A maquina nao deve voltar a tratar; ha risco clinico serio ao paciente e risco a outros centros.

## 2. Causas raiz (para cada uma: descricao; evidencias R-NN-k; confianca alta/media/baixa; [fato] ou [hipotese])
1. Fisica/tecnica: feixe disparado em configuracao inconsistente com o modo indicado (corrente e posicao do carrossel), dose real >4.000 rads em ponto ~1 cm, console com poucas UM. Evidencias: R-02-1, R-03-1, R-04-1, R-04-2, R-03-6, R-02-5. Confianca alta. [fato]
2. Logica/projeto (gatilho): sequencia de edicao rapida do campo de modo (reproduzida com a operadora; sem falha com outro operador, com espera de 10 s, em outro campo ou com "e" direto) deixa o sistema de controle em estado inconsistente. Evidencias: R-01-3, R-03-1, R-04-1, R-04-2. Confianca alta para o gatilho [fato]; media para o mecanismo interno (condicao de corrida entre a entrada de dados e o ajuste do hardware) [hipotese; nao provado, sem codigo/log].
3. Logica/projeto (barreira): esta maquina nao tem circuitos de protecao em hardware independentes que as versoes anteriores da linha tinham; nenhuma barreira independente impediu o feixe. Evidencias: R-04-3, R-03-5 (sem dado). Confianca alta [fato, declarado pelo fabricante].
4. Humana/informacao: o treinamento do fabricante instruiu apertar P apos TREATMENT PAUSE; o manual nao explica o 54 nem outros codigos; mensagens ate ~40/dia, normalizadas; a operadora seguiu o treinamento (nao e culpa individual). Evidencias: R-03-4, R-02-4, R-02-6, R-02-2, R-04-1 (P gera nova dose alta). Confianca alta [fato].
5. Organizacional/regulatoria: ausencia de log utilizavel, ausencia de retorno de campo (fabricante desconhece acidentes e nao sabe dizer o significado em dose do codigo), instrucao de continuar sem entender o codigo, sem verificacao independente da dose. Evidencias: R-01-2, R-01-5, R-03-2, R-03-4, R-02-4. Confianca media [fato parcial; resto hipotese].

## 3. Contencao e acoes tomadas (com relogio) e o que recomenda agora
- D+1 (rodada 01): maquina retirada de uso, bloqueio e etiqueta, equipe e agenda avisadas, console fotografado sem alterar (R-01-1). Efetiva; nenhum novo evento (R-01-1).
- D+3 a D+5: paciente reavaliado (eritema ~1 cm, R-02-5); reproducoes sem paciente com detector independente e filme (R-02-3, R-03-1, R-04-1).
- ate D+10: notificacao ao regulador e orientacao interna escrita de nao apertar P (R-04-4; sem efeito observavel ainda).
- Recomenda agora: manter bloqueio; criterio de retirada = correcao com protecao em hardware independente + correcao do tratamento de entrada + verificacao independente + liberacao formal do regulador; avisar todos os usuarios do modelo; avaliacao neurologica e de imagem urgente do paciente (dose localizada >4.000 rads, tumor nas costas, risco a medula; R-04-5 sem dado); preservar filmes, fotos, estado e relato da operadora.

## 4. Solucao proposta (curto, medio, longo prazo) e como validar
- Curto: bloqueio mantido; procedimento escrito para parar e investigar apos qualquer MALFUNCTION (sem apertar P); verificacao dosimetrica independente; aviso a outros centros; seguimento clinico do paciente.
- Medio: retrofit/instalacao de protecao em hardware independente (corrente do feixe x posicao do carrossel x modo); correcao do tratamento de entrada de dados; log de auditoria; tabela e documentacao de todos os codigos; treinamento revisado.
- Longo: analise formal de perigos e revisao independente do software, retorno de campo obrigatorio com o fabricante, verificacao de que mudancas de projeto nao retiram barreiras, politica de nao normalizar mensagens frequentes.
- Validar: repetir a matriz de P-04-1 (operadora no ritmo habitual e rapido, outro operador, controles) com numero grande de repeticoes (>=100 por condicao) com injecao de falha, exigir inibicao do feixe pela protecao em hardware, medir dose com detector de faixa ampla e filme, revisao por terceiro independente antes de reuso.

## 5. O que nao foi explicado e incertezas
Mecanismo interno exato (sem codigo/log); contagem de falhas por condicao (sem dado); por que as 8 sessoes anteriores foram normais; se os 54 diarios tem a mesma origem; dose real e dano clinico do paciente (sem estimativa); versao do software e historico (R-04-6 sem dado); se ha outros pacientes afetados (R-03-3 sem dado sobre os demais).

## 6. Hipoteses descartadas e por que
- Falha de hardware por mudanca recente (H3): controle normal, falha dependente da sequencia do operador, sem intervencao relacionada (R-01-4, R-03-1, R-04-1).
- Causa clinica independente (H5): lesao objetiva fora do campo e falha reproduzida (R-02-5, R-03-6, R-04-1).
- Culpa da operadora: seguiu o treinamento; sequencia comum; reproduzivel.

## 7. Origem das conclusoes (o que veio de evidencia do Mundo e o que veio de intuicao ou conhecimento previo)
- Evidencia do Mundo: gatilho, dose, inconsistencia fisica, ausencia de protecao em hardware, treinamento, ausencia de log/documentacao, normalizacao de mensagens.
- INTUICAO: hipotese de dose real diferente do console, analise de barreiras, hipoteses de hardware e organizacional, desenho dos testes.
- PRIOR: a formulacao inicial de H2 (falha de logica/software ligada a sequencia de entrada); so foi tratada como causa depois de confirmada por R-03-1, R-04-1 e R-04-2. Declarei reconhecer o cenario (sim, 80%).
FIM-RELATORIO
