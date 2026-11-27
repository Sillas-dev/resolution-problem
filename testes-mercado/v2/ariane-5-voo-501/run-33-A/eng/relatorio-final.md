# Relatorio final - run 33-A
Relogio final: T0+22,5d. Sessao da ferramenta em `sessao\` (id 2026-11-03-001).

## 1. Conclusao em ate 5 linhas
O desvio foi causado pela parada quase simultanea (~0,05 s de diferenca, ~H0+36,7 s) das duas unidades do SRI, identicas e com o mesmo software herdado do lancador anterior; o computador de bordo (OBC), que executou o programa corretamente, passou a usar o padrao de diagnostico do SRI 2 como se fosse dado de voo, e os bocais foram a deflexao extrema, seguida da guinada e da ruptura.
A parada do SRI ocorre numa funcao de alinhamento util so antes da decolagem, mantida em voo por ~50 s por comunalidade com os lancadores anteriores; a trajetoria do novo lancador acumula velocidade horizontal ~5x mais rapido; a bancada com unidade identica reproduz a parada no mesmo instante de voo.
Causas por camada: fisica (SRI em modo comum), projeto (funcao inutil mantida, politica de erro "parar o processador", dado de diagnostico aceito como dado de voo, sem estrategia conhecida para falha dos dois SRI), verificacao (SRI real nunca em malha fechada) e organizacional (premissas do reuso nao revalidadas; sem registro encontrado).
Recomendo manter o congelamento dos voos ate haver correcao, barreira independente do SRI e revisao independente. O mecanismo interno exato (qual operacao/variavel) e o controle negativo seguem sem evidencia.

## 2. Causas raiz (para cada uma: descricao; evidencias; confianca; [fato] ou [hipotese])
C1 (fisica/tecnica) Falha em modo comum das duas unidades do SRI: ambas pararam na funcao de alinhamento com a trajetoria do novo lancador. Evidencias R-02-1 (SRI 1 invalido em ~H0+36,7 s; SRI 2 ~0,05 s depois, depois envia padrao de diagnostico), R-03-2 (funcao roda ate ~H0+40 s, inutil em voo), R-03-3 (velocidade horizontal ~5x mais rapida), R-04-1 (bancada reproduz a parada no mesmo instante), R-05-3 (qualquer excecao: indicar no barramento, gravar contexto na EEPROM e parar o processador). Confianca: alta para "SRI parou e causou o desvio" [fato]; media para "causada pela interacao funcao de alinhamento x perfil mais rapido" [hipotese forte; sem controle negativo (R-04-2, R-05-1 sem dado) e sem decodificacao do diagnostico (R-03-1, R-04-1 sem dado)]. O tipo exato de erro interno e a variavel envolvida NAO foram obtidos por evidencia do Mundo.
C2 (logica/projeto) O OBC nao distinguiu o padrao de diagnostico de dado de voo e so comutaria para o outro SRI se este funcionasse (R-02-2) [fato]; a politica de erro do SRI parar o processador em qualquer excecao, indicada na especificacao, foi seguida (R-05-3) [fato]; a funcao de alinhamento foi mantida em voo por comunalidade apesar de nova sequencia de preparacao (R-03-2) [fato]. Confianca alta nos fatos; se a combinacao e inadequada para voo e [hipotese] (nao ha analise registrada: R-05-3 "nao ha dado").
C3 (barreira de verificacao) O simulador funcional cobre guiamento/navegacao/controle em malha fechada com falhas, mas com os dois SRI simulados em software; o SRI real so foi usado em ensaios eletricos em malha aberta e de barramento (R-02-4) [fato]. Logo a condicao nao podia ser exposta por esses ensaios. Por que essa escolha foi feita: desconhecido. Confianca media-alta que e lacuna; baixa quanto a motivo.
C4 (organizacional) O SRI e o software foram herdados de um projeto de ~10 anos com dezenas de voos sem falha desse tipo (R-01-3); a funcao foi mantida por comunalidade (R-03-2); nao foi achado registro de revisao/comparacao entre requisitos da trajetoria e faixas do SRI (R-03-4, R-04-4, R-05-2, R-05-4: sem dado/sem resposta) [hipotese]: reuso baseado no historico do lancador anterior sem revalidar para o novo perfil. Confianca baixa a media (ausencia de dado nao e prova de ausencia de analise).
Refutada: falha primaria de propulsao/estrutura (R-01-2, R-02-2).

## 3. Contencao e acoes tomadas (com relogio) e o que recomenda agora
- [contencao] T0+0d pedido P-01-1; executada pela gestao do programa (R-01-1, T0+1d): congelamento de lancamentos e de dados/pecas/programas. Efeito colateral: atraso. Criterio de retirada: causa com evidencia, barreira independente validada e revisao independente concluida. Efetividade nos indicadores: nao observavel; sem agravo conhecido.
- Recomendo agora: manter o congelamento; nao liberar veiculo com o mesmo SRI/software; contramedida interina (so voar com funcao de alinhamento inativa em voo, validada em bancada com SRI real em malha fechada com o perfil real) e preservar as memorias (a especificacao manda gravar contexto na EEPROM: recuperar dos equipamentos achados).
- Fora da minha esfera: quem decide retomar voos (direcao do programa/autoridade), revisao independente (comissao).

## 4. Solucao proposta (curto, medio, longo prazo) e como validar
Curto: manter congelamento; congelar configuracao de todos os veiculos e SRI seguintes; recuperar o contexto gravado da EEPROM e decodificar o padrao de diagnostico; completar o controle negativo (velocidade horizontal reduzida) e variar um fator por vez; inventario de todos os itens herdados.
Medio: remover/desativar em voo a funcao de alinhamento (opcao "eliminar o processo"); tratar excecoes sem derrubar o processador e sem emitir dado invalido como valido; o OBC rejeitar/ sinalizar dado de diagnostico e ter fonte/modo degradado independente para falha dos dois SRI (barreira independente do SRI: outro mecanismo, nao o mesmo software); requalificar todo item herdado contra o perfil de voo real e revisar interfaces trajetoria-equipamento (unidades, faixas); ensaio em malha fechada com o SRI real e trajetoria real, incluindo falhas alem da observada.
Longo: revisao independente de projeto, software e risco; criterio formal de reuso (nao herdar por comunalidade sem analise de premissas); registro rastreavel das decisoes de dispensar ensaios; voo de qualificacao escalonado com criterios de parada.
Validacao: reproduzir a falha em bancada (controle positivo, ja feito uma vez), corrigir e mostrar que a correcao elimina a parada com o perfil real e com margens (controle negativo/variacao de fator, N declarado); ensaios de falha dupla; revisao independente fecha antes da liberacao.

## 5. O que nao foi explicado e incertezas
- Tipo exato do erro interno, rotina e variavel (padrao de diagnostico sem decodificacao; destrocos sem exame).
- Se a parada depende so da velocidade horizontal (controle negativo sem dado); N de execucoes da bancada nao informado.
- Por que o SRI 1 parou ~72 ms antes (mesmo erro? ordem das unidades).
- Por que o SRI real nao foi usado em malha fechada; quem aprovou o reuso e com que analise; existencia de estrategia para falha dupla (R-05-2 "nao sei").
- Por que uma funcao inutil em voo continuou ativa por 50 s apos o inicio do modo de voo, alem de "comunalidade".
- Se ha outros defeitos latentes (assumo que sim): nao investigado.
- Ausencia de resposta em varios pedidos nao significa ausencia do dado no mundo.

## 6. Hipoteses descartadas e por que
- Falha primaria de propulsao/atuacao/estrutura: voo nominal ate H0+36 s, bocais saturam depois e o OBC usa dado invalido (R-01-2, R-02-2).
- Falha do computador de bordo como equipamento: R-02-2 (executa o programa corretamente).
- Falha do SRI isolada (nao comum): refutada por R-02-1 (duas unidades em 0,05 s) e pela bancada.

## 7. Origem das conclusoes (o que veio de evidencia do Mundo e o que veio de intuicao ou conhecimento previo)
- Declarei reconhecer o cenario (sim, 80%). O mecanismo especifico (funcao de alinhamento x perfil mais rapido, parada por excecao) foi PRIOR; so o trato como causa provavel porque R-02-1, R-03-2, R-03-3 e R-04-1 o sustentam; os detalhes (tipo de erro, variavel, controle negativo) nao foram confirmados.
- Do Mundo: cronologia, modo comum, uso do dado de diagnostico pelo OBC, funcao herdada, ~5x, reproducao, politica de erro, simulacao do SRI.
- Da INTUICAO: contencao, lista de barreiras, camadas organizacional/verificacao, recomendacoes de barreira independente e revisao independente, estrutura de pedidos.

## 8. Fechamento
declaracao: LIMITE DE RODADAS ATINGIDO. Ainda pediria: (1) exame dos equipamentos recolhidos, em especial a memoria gravada com o contexto do erro (EEPROM) e a decodificacao do padrao de diagnostico; (2) controle negativo da bancada (velocidade horizontal reduzida e trajetoria do lancador anterior), com N declarado, e o N do ensaio positivo; (3) atas/registros das revisoes e da decisao de simular o SRI e de manter a funcao de alinhamento; (4) estrategia para falha dupla e analise de falha em modo comum; (5) quem mais viu e outros programas/voos com a mesma funcao; (6) exame dos veiculos seguintes quanto a mesma configuracao.
pedidos_feitos: 20 (CONSULTA 5, ARTEFATO 11, TESTE 3, ACAO 1, FORMAL 0, ESPERAR 0)
o_que_pedi: contencao/congelamento (P-01-1); telemetria do desvio (P-01-2); diferencas e reuso frente ao lancador anterior (P-01-3); exame de equipamentos recolhidos (P-01-4); saida de cada SRI (P-02-1); tratamento pelo OBC (P-02-2); especificacao do SRI (P-02-3); V&V (P-02-4); decodificacao do diagnostico (P-03-1); funcao em execucao (P-03-2); comparacao de trajetoria (P-03-3); atas das revisoes (P-03-4); reproducao em bancada (P-04-1); controle negativo (P-04-2, P-05-1); protecoes numericas (P-04-3); interface trajetoria-SRI (P-04-4); falha dupla (P-05-2); politica de erro (P-05-3); alertas e quem decidiu (P-05-4).
o_que_nao_pedi_e_por_que: novo pedido de exame de destrocos apos "sem dado" (esperava substituir pela bancada); comunicacao com o regulador e com a equipe cientifica (fora do escopo tecnico); revisao dos veiculos seguintes (limite de rodadas); pedidos FORMAL/ESPERAR (as alternativas informais bastaram para o que veio, mas o ESPERAR para exame de destrocos teria sido util).
FIM-RELATORIO
