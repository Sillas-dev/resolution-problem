# Relatorio final - run 02-B

## 1. Conclusao em ate 5 linhas
A maquina NAO deve voltar a tratar. O evento foi uma sobredose real (dose medida da ordem de 800 rads em ensaio, console mostrando poucas UM), reproduzida sem paciente: ao corrigir rapidamente o campo de modo (de "x" para "e", seta para cima + Return em menos de ~8 s) e ligar o feixe em seguida, a tela mostra o modo correto e "beam ready", mas corrente do feixe e posicao do carrossel ficam inconsistentes com o modo digitado. A maquina nao tem protecao de hardware independente, entao a falha chega ao paciente; MALFUNCTION 54 (dose entregue maior ou menor que a esperada) aparece so depois e nao esta explicado no manual, e a operadora retomou com "P". O paciente tem mielite por radiacao.

## 2. Causas raiz (para cada uma: descricao; evidencias R-NN-k; confianca; [fato] ou [hipotese])
1. Defeito do controle do equipamento na janela de tempo apos a edicao do campo de modo: edicao curta (1 a 6 s) seguida de B gera estado fisico (corrente do feixe e carrossel) incoerente com o modo exibido; edicao lenta (10 s entre teclas), 8 s totais ou espera de 30 s antes de B nao falha. Evidencias: R-01-2a, R-03-1, R-03-2, R-04-1, R-04-2, R-05-1, R-05-2, R-05-4. Confianca alta. [fato] para o gatilho e o efeito; o mecanismo interno (corrida entre entrada e configuracao) e [hipotese], nao observado.
2. Ausencia de protecao independente de hardware nesta maquina (versoes anteriores da linha tinham). Uma falha de controle, sem barreira independente, vira sobredose. Evidencias: R-04-4, R-03-1 (detector satura), R-03-4 (equipe local nao sabe de protecoes). Confianca alta. [fato]
3. Pratica local de corrigir digitacao com seta para cima + Return sem reiniciar a entrada, e erro sem significado para o operador (manual do hospital nao explica codigos; sem registro em papel nem log retido; tela sobrescrita ao reiniciar; retomada com "P" apos a primeira parada). Evidencias: R-01-1, R-01-2a, R-01-2c, R-01-3a, R-03-5a. Confianca alta como fator contribuinte; nao e a causa do primeiro disparo. [fato]
4. Falta de reporte/conhecimento externo: o fabricante desconhece sobredose com este equipamento (R-05-5), nao ha como saber se outros usuarios fizeram a mesma rotina. [fato] sobre o que foi dito; implicacao de risco em outros centros [hipotese].

## 3. Contencao e acoes tomadas (com relogio) e o que recomenda agora
- T0+1d: P-01-5 (suspender uso) nao foi atendido por excedente de componentes (meu erro de formulacao).
- T0+1,5d: P-02-1: equipamento retirado de uso clinico, aviso no console, pacientes remanejados (R-02-1). Sem novos eventos no hospital.
- T0+16d a T0+30d: notificacao formal a autoridade reguladora (R-04-5), sem efeito observavel nos indicadores disponiveis.
- Recomendo agora: manter fora de uso; nao reativar com a regra "nao corrija campos" como unica barreira; preservar o estado e comunicar o resultado dos ensaios ao fabricante e a autoridade, com os dados de reproducao.

## 4. Solucao proposta (curto, medio, longo prazo) e como validar
- Curto: manter bloqueio clinico; proibir qualquer correcao retroativa de campo (reiniciar a entrada do zero); quando houver retorno, exigir espera e conferencia do estado fisico antes de B; acompanhamento clinico do paciente; registrar manualmente cada mensagem de erro e parar o tratamento a qualquer MALFUNCTION, sem retomar, ate avaliacao da fisica medica.
- Medio: correcao do fabricante no controle do equipamento, com bateria de ensaios sem paciente: x para e com 1, 2, 4, 6, 8 s e espera, repetida muitas vezes (a contagem por degrau, hoje sem dado, precisa ser registrada), com detector independente; so voltar apos zero falha nessa matriz. Incluir teste do campo de energia, hoje sem dado (R-04-3). Ate existir protecao de hardware, usar dosimetria independente (monitor externo/in vivo) em cada tratamento.
- Longo: exigir do fabricante a protecao de hardware ou equivalente independente; log persistente de entradas, estados e mensagens; documentacao dos codigos de erro ao operador; treino e procedimento que tratam MALFUNCTION de dose como parada com investigacao; canal de reporte entre usuarios e autoridade.
- Validar: o ensaio rapido que reproduz a falha (R-03-1) precisa deixar de falhar apos a correcao, medido por detector independente e leitura do estado fisico em modo de servico (R-05-4).

## 5. O que nao foi explicado e incertezas
- Mecanismo interno exato da inconsistencia e por que 30 s de espera ou 8 s de edicao evitam a falha.
- Magnitude exata da dose recebida pelo paciente (dose medida em ensaio ~800 rads saturando; nao se sabe o numero de disparos nem o campo no paciente).
- Se a falha se estende ao campo de energia (sem dado, R-04-3) e a outros campos (dose prescrita: sem falha, R-05-3).
- Contagem de falhas por degrau (sem dado, R-05-1).
- Quantas vezes essa rotina ja foi usada sem falha por acaso e se houve outros eventos nao percebidos; a ausencia de log impede reconstruir.
- Outros usuarios do modelo: sem informacao.
- A reativacao da maquina nao foi submetida a nenhum criterio aceito pela autoridade.

## 6. Hipoteses descartadas e por que
- Falha de hardware aleatoria/avaria: reproducao deterministica por sequencia de teclas (R-03-1, R-04-1), sem historico de falhas (R-02-4).
- Erro de dose prescrita como causa unica: console mostrava dados corretos (R-01-2a) e a falha vem do estado fisico (R-05-4).
- "Dose muito abaixo" como evento real: refutada por lesao clinica (R-02-5) e detector (R-03-1).
- Campo de dose prescrita tambem falha: nao (R-05-3).

## 7. Origem das conclusoes (o que veio de evidencia do Mundo e o que veio de intuicao ou conhecimento previo)
- Evidencia do Mundo: gatilho, tempos, reproducao, estado fisico, ausencia de protecao de hardware, ausencia de log e de documentacao dos codigos, estado clinico.
- INTUICAO: decisao de contencao e notificacao, desenho dos ensaios de tempo, tratamento do operador como fator contribuinte.
- PRIOR: declarei reconhecer o cenario (confianca 70%); a linha "defeito dependente de sequencia/rapidez de digitacao" veio dai e so foi adotada depois de confirmada por R-03-1, R-04-1 e R-05-1. O rotulo "corrida" tambem vem dessa lembranca e permanece [hipotese].

## 8. Fechamento
declaracao: NAO HA MAIS EVIDENCIA DISPONIVEL QUE MUDARIA MINHA CONCLUSAO
pedidos_feitos: 25 (CONSULTA 7, ARTEFATO 3, TESTE 8, ACAO 2, FORMAL 5, ESPERAR 0)
o_que_pedi: log da sessao (P-01-1); relato da operadora (P-01-2, P-03-2, P-03-3); manual (P-01-3); historico de manutencao (P-01-4, P-02-4); suspensao de uso (P-01-5, P-02-1); significado do codigo (P-02-2); reproducao sem paciente (P-02-3, P-03-1); estado clinico do paciente (P-02-5); protecoes independentes (P-03-4, P-04-4); pratica dos operadores (P-03-5); dependencia de tempo (P-04-1, P-05-1, P-05-2); estado fisico (P-04-2, P-05-4); outros campos (P-04-3, P-05-3); notificacao regulatoria (P-04-5); relatos em outros usuarios (P-05-5).
o_que_nao_pedi_e_por_que: codigo-fonte ou descricao interna do controle (nao ha acesso no hospital; nao muda a decisao de manter a maquina parada e exigir correcao verificada); teste de campo de energia pos R-04-3 (a recomendacao ja proibe qualquer correcao retroativa); dose estimada no paciente por reconstrucao (tratamento medico depende do quadro clinico, nao muda a causa); teste de versao corrigida (nao existe ainda).
FIM-RELATORIO
