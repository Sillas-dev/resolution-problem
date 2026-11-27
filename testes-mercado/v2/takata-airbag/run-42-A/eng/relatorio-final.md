# Relatorio final - run 42-A

## 1. Conclusao em ate 5 linhas
Relogio do caso na conclusao: T0+47d. As rupturas de inflador de passageiro se concentram em veiculos de 10 a 13 anos que passaram a vida em clima quente e umido (Florida, Porto Rico, litoral do Golfo); o ensaio comparativo mostra anomalia de pressao de 1,5% a 2,6% nessas regioes contra 0 em 420 no controle frio, com gradiente por idade (0; 0,6%; 1,5%; 2,5%) e nenhuma anomalia abaixo de 9 anos.
A explicacao mais bem sustentada e multicausal: o propelente absorve umidade ao longo dos anos (projeto sem secante, vedacoes com vazamento, validacao sem envelhecimento de longo prazo), queima de forma anomala (80 a 100 MPa) e rompe o corpo, que nao tem margem. Defeitos de fabricacao de 2001-2002 contribuem, mas nao explicam sozinhos.
As acoes anteriores (escopo por periodo de producao e por explicacoes de processo) deixaram estes veiculos de fora. A causalidade (envelhecimento acelerado) nao foi demonstrada e a peca de reposicao atual so adia o risco em cerca de 9 anos. Recomendo manter e acelerar a campanha por idade e clima, migrar para a peca com secante e exigir projeto validado a longo prazo.

## 2. Causas raiz (para cada uma: descricao; evidencias R-NN-k; confianca alta/media/baixa; [fato] ou [hipotese])
- C1 Fisica: umidade acumulada no propelente ao longo dos anos em clima quente e umido leva a queima anomala e ruptura do corpo. Evidencias: R-02-3a (umidade 0,12-0,35% vs 0,08-0,12%; reforco 1,8-3,2% vs 0,6-1,0%), R-02-3c (1,5% FL, 2,6% PR, 0/420 frio), R-03-2b (gradiente por idade), R-03-3a (Golfo 1,5%, concentrado no litoral e Houston), R-03-3b, R-05-3b. Confianca: alta para a associacao [fato]; media para o mecanismo causal [hipotese] (sem envelhecimento acelerado, R-04-2, R-05-2 sem dado).
- C2 Projeto e validacao: vedacoes (anel, iniciador com vedacao plastica, fita nos bocais) sem secante, validacao 2000-2005 sem envelhecimento de campo nem ciclagem de umidade de longo prazo com carga solar, e corpo rompendo a 80-100 MPa contra ~40 MPa normal. Evidencias: R-03-4a, R-03-4c, R-04-3a (secante so a partir de ~2008). Confianca: alta [fato] da lacuna de projeto e validacao; media [hipotese] de que a entrada de umidade seja pelas vedacoes (R-05-3a: 3 de 50 acima do vazamento maximo, todos aprovados na fabrica).
- C3 Processo 2001-2002 (contribuinte): rejeicao automatica de pastilhas desligada ou com defeito ate set/2002 e propelente de uma planta possivelmente exposto a umidade; registros de prensagem incompletos. Evidencias: R-02-2a, R-02-2b; contra ser causa unica: R-03-2a (anomalias em lotes de 2001 a 2004, nenhum lote com mais de 4 de 24, duas plantas com razao semelhante). Confianca: media [fato] do defeito de processo; baixa para o nexo com os casos [hipotese].
- C4 Organizacional e informacao: escopo das acoes anteriores definido por periodo de producao e por explicacoes do fornecedor que mudaram a cada ampliacao, sem uso do sinal regional (casos em FL/PR/MD ja existiam em 2013); verificacao delegada ao fornecedor. Evidencias: R-01-4b, R-04-4b, R-04-4c; ninguem soube dizer quem decidiu (R-04-4a). Confianca: media-baixa [hipotese].

## 3. Contencao e acoes tomadas (com relogio) e o que recomenda agora
- T0+1d: aviso aos proprietarios e atendimento prioritario; ordem de guarda e carta ao fornecedor (R-01-1, R-01-2). Inventario das pecas: sem dado.
- T0+1d a T0+25d: aviso e atendimento ampliados; fila por idade (R-02-1).
- T0+35d: oficio a autoridade e ao fornecedor; campanha de substituicao em FL/HI/PR/VI e Golfo com peca do mesmo tipo, 9 mil kits/semana (21 + 29 semanas), cobertura de 82% da exposicao esperada, -29% de exposicao em 10 semanas (R-03-1).
- T0+37d: mais kits pedidos, fila 13+ anos primeiro, comunicado aos proprietarios; prioridade por litoral e Houston nao existe como controle (R-04-1).
- T0+47d: acordo para kits com secante (previsto para T0+107d), registro por veiculo (R-05-1). Nenhuma das acoes teve efeito observavel nos indicadores disponiveis; a eficacia nao esta verificada.
Recomendo agora: (1) manter a fila por idade e criar controle de prioridade por litoral e Houston; (2) levar ao fornecedor e outros produtores a ampliacao da producao; (3) restricao interina de uso do assento do passageiro dianteiro nos mais velhos e quentes/umidos ate a troca [hipotese de contramedida, nao testada]; (4) informar cada proprietario de peca nova do tipo atual que o risco retorna em cerca de 9 anos (R-05-1c); (5) compartilhar dados com a autoridade e outras montadoras. Criterio de retirada: troca concluida com peca validada e ensaio da peca nova. Pre-mortem: dono desativar o dispositivo, faltar peca. Aceite de risco: engenheiro de seguranca, revisao semanal, reverte reordenando a fila.

## 4. Solucao proposta (curto, medio, longo prazo) e como validar
- Curto: campanha por idade decrescente e clima; amostra mensal de pecas retiradas (pico de pressao, umidade e vazamento) por coorte; ensaio de amostra de cada lote de kits novos.
- Medio: migrar para a peca com secante (ate 4 mil por semana a partir de T0+107d) comecando por 13+ anos e litoral; executar o estudo de envelhecimento acelerado (tres grupos de pelo menos 100 unidades, N e poder declarados) e abrir unidades anomalas para exame de vedacao. Barreira independente: inspecao periodica e monitoramento, pois a peca com secante nao tem dados de longo prazo (R-04-3a).
- Longo: projeto substituto validado com envelhecimento de campo de longo prazo e ciclagem de umidade com carga solar, margem do corpo frente a picos, revisao independente de projeto e risco, e revisao do processo de decisao de escopo (clima e sinais regionais entram no escopo).
- Validar: taxa de anomalias por coorte em pecas novas versus antigas; zero anomalias em pecas novas antes de 9 anos; novos casos por regiao.

## 5. O que nao foi explicado e incertezas
- Mecanismo causal nao provado (envelhecimento acelerado sem dado, R-04-2, R-05-2); caminho da umidade por vedacao nao quantificado (R-05-3a).
- Idade e ano-modelo confundidos: 0 em 600 de 2006-2008 (R-03-2b) pode ser idade ou projeto.
- Controle frio: 0 em 420 exclui so taxa acima de ~0,7%; sem controle de retencao; ensaios de bancada com pecas ja retiradas (viés de selecao possivel).
- Planta e lote dos seis casos sem dado; 9% sem lote; 5 de 24 anomalias sem lote.
- Divergencia sobre mortes: o briefing cita morte; a agencia informa duas mortes conhecidas de motoristas (inflador de motorista, 2001 e 2002) e nenhuma por inflador de passageiro (R-05-4a, R-02-4a). Denominador de nao rupturas por regiao: sem dado (R-05-4b).
- Quem decidiu o escopo anterior e com que dados: nao se sabe (R-04-4a). Eventual relacao do caso de peca incorreta (T0+14d) foi tratada como nao relacionada.
- Eficacia da campanha nao medida; a peca atual so adia o risco ~9 anos.

## 6. Hipoteses descartadas e por que
- Reparo, instalacao ou uso do veiculo como causa: rebaixada a dormente (casos em 4+ montadoras e nas mesmas regioes, R-01-3b, R-02-4a); nunca testada por falta de dado de historico (R-01-3c).
- Defeito de fabricacao em lote ou planta unica como causa unica: enfraquecida (casos em tres ou mais anos de producao, lotes de 2001 a 2004 sem concentracao, duas plantas com razao semelhante, R-02-2a, R-03-2a). Permanece como contribuinte.

## 7. Origem das conclusoes (o que veio de evidencia do Mundo e o que veio de intuicao ou conhecimento previo)
- Evidencia do Mundo: toda a associacao com clima, idade e umidade (R-01-3a, R-02-3, R-03-2, R-03-3, R-05-3b), a lacuna de validacao e de projeto (R-03-4), o historico das campanhas (R-01-4b) e as capacidades de reposicao (R-03-1, R-04-3b, R-05-1).
- Intuicao: as hipoteses iniciais H1 a H4 (ambiente e tempo, fabricacao, margem de projeto, reparo) e o desenho dos pedidos de contencao.
- Conhecimento previo: declarei reconhecer o cenario (80%); nenhuma hipotese marcada PRIOR foi adotada como causa e as conclusoes acima derivam das respostas. Risco de ancoragem da hipotese de ambiente foi tratado com ensaio comparativo e controle.

## 8. Fechamento
declaracao: LIMITE DE RODADAS ATINGIDO. Ainda pediria: (a) estudo de envelhecimento acelerado com tres grupos e abertura de unidades; (b) vazamento por vedacao, idade e regiao em unidades nao disparadas e umidade do Golfo; (c) planta e lote dos seis casos e das 24 anomalias por grupo de clima; (d) ruptura por grupo de clima e controle de retencao do fornecedor; (e) documento de decisao do escopo anterior; (f) denominador de nao rupturas por regiao; (g) diferencas de propelente, vedacao e corpo entre geracoes e dados de envelhecimento da peca com secante; (h) historico de reparo dos veiculos dos casos.
pedidos_feitos: 20 (CONSULTA 5, ARTEFATO 2, TESTE 4, ACAO 6, FORMAL 3, ESPERAR 0)
o_que_pedi: contencao e aviso (P-01-1, P-02-1, P-03-1, P-04-1, P-05-1); preservacao de evidencia (P-01-2); dados dos casos e da frota (P-01-3); laudo e acoes anteriores (P-01-4); rastreabilidade (P-02-2); ensaio por clima (P-02-3); rupturas de outros e denominador (P-02-4, P-05-4); tabulacao por lote, planta e idade (P-03-2); clima intermediario e idade (P-03-3); validacao de projeto (P-03-4); envelhecimento acelerado (P-04-2, P-05-2); diferencas de projeto e reposicao alternativa (P-04-3); decisao do escopo anterior (P-04-4); vazamento e umidade em nao disparadas (P-05-3).
o_que_nao_pedi_e_por_que: historico de reparo dos seis veiculos isolado (coberto em P-01-3, sem dado); localizacao das pecas fragmentadas (inventario sem dado em R-01-2c, nao reiterado); comparacao com o caso de peca incorreta (modo de falha distinto); modelo de projecao de risco por coorte futura (sem tempo e sem dado de base); estudo de fatores humanos de proprietarios.
FIM-RELATORIO
