# Relatorio final - run 44-A

## 1. Conclusao em ate 5 linhas
O veiculo foi perdido porque os dois equipamentos de referencia inercial (SRI, ativo e reserva, mesmo software herdado do lancador anterior) pararam por uma excecao de software em ~H0+36,7 s: a conversao de uma variavel interna (BH) de ponto flutuante de 64 bits para inteiro de 16 bits excedeu 32.767 com a trajetoria do novo lancador. O calculo de BH pertence a uma funcao de alinhamento que so serve antes da decolagem, mas continuava ativa ate ~40 s apos a decolagem por "comunalidade". O computador de bordo passou a usar o padrao de diagnostico do SRI como dado de voo, os bocais foram a deflexao extrema, o veiculo guinou, rompeu e foi destruido.
A causa se reproduziu em bancada (positivo com a trajetoria do novo; negativo com a do anterior). O defeito escapou porque a premissa herdada (faixa de BH valida so para a trajetoria anterior) nao foi revalidada, a trajetoria do novo ficou fora dos requisitos, nenhum ensaio do SRI cobriu a sequencia e a trajetoria do novo e as revisoes nao examinaram as limitacoes do software nem o alinhamento em voo.
Corrigir so o gatilho nao basta: restam duas variaveis desprotegidas, a politica de parar o processador em qualquer excecao, a redundancia identica e a ausencia de teste em malha fechada. Recomendo manter a suspensao dos voos.

## 2. Causas raiz (para cada uma: descricao; evidencias R-NN-k; confianca alta/media/baixa; [fato] ou [hipotese])
1. Fisica/tecnica: excecao de operando na conversao float64 -> int16 de BH (> 32.767) no mesmo ponto do codigo nos dois SRI, ~0,05 s de diferenca; reproduzida em bancada com a trajetoria do novo (excecao a ~36,7 s, BH cruza 32.767) e nao reproduzida com a do anterior (BH em 25-40% do limite). Evidencias: R-02-2a, R-03-1a/b/c, R-04-1a/1b, R-01-2a/2c. Confianca alta. [fato]
2. Logica/projeto (a): funcao de alinhamento, inutil em voo (R-03-3a), roda ate ~40 s apos a decolagem, mantida por comunalidade com os lancadores anteriores, onde existia para reiniciar a contagem apos retencao (usada uma vez em 1989) (R-03-3b/c). Confianca alta. [fato]
3. Logica/projeto (b): politica de especificacao "qualquer excecao: indicar falha, gravar contexto, parar o processador" (R-02-2a) combinada com redundancia identica (ativo e reserva, mesmo software e mesma entrada) fez a redundancia falhar por modo comum (R-03-1c). Confianca alta. [fato]
4. Logica/projeto (c): o computador de bordo usa as mensagens do SRI ativo, inclusive o padrao de diagnostico, como dado de voo, o que explica a guinada (R-01-2b/2c, R-05-1b). Confianca media-alta (ensaio em banca; comandos de bocal e modo degradado: sem dado, R-05-1a/1c). [fato em banca; hipotese quanto ao voo]
5. Processo/informacao: a analise que concluiu que BH nao excederia a faixa foi feita com a trajetoria do lancador anterior e e correta para ela (R-02-4b); a especificacao nao traz restricoes operacionais (faixa de velocidade horizontal) e elas nao eram checadas contra a trajetoria do novo; o projeto concordou em nao incluir a trajetoria do novo nos requisitos (R-02-4a); ensaios ambientais rigorosos, mas nenhum ensaio do SRI sob a sequencia de contagem, voo e trajetoria do novo (R-02-4c). Confianca alta. [fato]
6. Organizacional: as revisoes trataram milhares de itens, nao analisaram limitacoes do software do SRI nem as implicacoes do alinhamento em voo, nenhuma ata registra a pergunta se o alinhamento deveria continuar apos a decolagem e houve pouca participacao de especialistas externos (R-04-3a/b); quem decidiu a omissao da trajetoria e quem aprovou, com que informacao e independencia: sem dado (R-03-4a/b, R-04-3c). Confianca media (o conteudo das revisoes e [fato]; a razao da omissao, pressao de prazo ou custo e [hipotese]).

## 3. Contencao e acoes tomadas (com relogio) e o que recomenda agora
- T0+0d: pedido P-01-1 (ACAO): suspender de forma reversivel novos lancamentos e preservar dados, equipamentos, registros e versoes. Executada (R-01-1b, entregue ate T0+3d); a gestao afirma que cessa a exposicao (R-01-1a). Efeito colateral: atraso e custo (decisao da gestao).
- Criterio de retirada: causa(s) confirmada(s) (ja feito para a tecnica), correcao requalificada em malha fechada com o equipamento real e a trajetoria de cada missao, barreira independente do SRI, parecer de revisao independente.
- Recomendo agora: manter a suspensao; nao liberar o equipamento herdado, nem a correcao isolada (R-05-4a/b); a gestao e quem decide, e os outros usuarios do equipamento ou software devem ser avisados (sem dado: R-05-3b).
- Evidencias a preservar: memorias dos SRI recolhidos (copia ja usada), telemetria, versoes do software, atas, dossie de qualificacao.

## 4. Solucao proposta (curto, medio, longo prazo) e como validar
- Curto: manter a suspensao; encerrar a funcao de alinhamento na decolagem (R-05-4a: reduz fortemente o risco, requer alteracao, requalificacao e regressao em semanas); proteger as conversoes (saturacao e verificacao de faixa) e analisar as duas variaveis desprotegidas com a trajetoria do novo (R-05-4b); preservar evidencias.
- Medio: mudar a politica de erro (nao parar o processador por excecao nao critica; sinalizar e manter ultimo valor valido); no computador de bordo, descartar dado invalido e padrao de diagnostico e ter modo degradado; barreira independente (redundancia diversa, outra fonte de atitude); qualificacao do SRI real em malha fechada sob a sequencia de contagem, voo e trajetoria do novo; incluir a trajetoria e as restricoes operacionais (faixa de BH) nos requisitos e na especificacao.
- Longo: revisao independente de projeto, software e risco com especialistas externos; politica de reuso (justificar cada funcao herdada e reverificar a premissa a cada mudanca de perfil de voo); verificar margem (% do limite) de cada variavel antes de cada missao; FTA residual depois da correcao.
- Validacao: bancada com controle positivo (software original reproduz a falha) e negativo (trajetoria anterior sem excecao), ja feitos; repetir com a correcao e injecao de falhas alem da observada (outras variaveis, falha dupla do SRI, dado invalido), sem excecao e com erro de atitude dentro do requisito; criterio de retorno ao voo definido antes pela revisao independente.

## 5. O que nao foi explicado e incertezas
- Como o computador de bordo comanda os bocais na falha e se existe modo degradado: sem dado (R-05-1a/1c, R-04-4a/b/c). Banca mostra que usa o padrao como dado de voo (R-05-1b).
- Por que as outras variaveis da funcao eram protegidas (ou nao) e por que BH nao: o fornecedor nao sabe (R-04-2a/b). Restam duas variaveis desprotegidas sem analise com a trajetoria do novo (R-05-4b).
- Quem decidiu omitir a trajetoria, quem aprovou, independencia dos revisores: sem dado (R-03-4a/b, R-04-3c).
- Se houve simulacao de voo completo com o SRI real ou modelo: sem resposta (R-05-2a/b/c; destinatario errado).
- Se outros veiculos ou programas usam o mesmo equipamento ou software: sem dado (R-05-3a/b).
- O teste de bancada nao reproduz o voo completo (limitacao de fidelidade).

## 6. Hipoteses descartadas e por que
- Falha de hardware independente dos SRI: sem defeito nos giroscopios a laser nem acelerometros dos dois (R-01-3b); dois equipamentos identicos falharam em ~0,05 s; erro logico registrado.
- Anomalia de propulsao: voo nominal ate ~36 s; as deflexoes extremas vieram depois da falha dos SRI (R-01-2a/2b).
- Carga estrutural/aerodinamica como causa primaria: a ruptura segue a guinada abrupta, que segue a falha dos SRI (consequencia).

## 7. Origem das conclusoes (o que veio de evidencia do Mundo e o que veio de intuicao ou conhecimento previo)
- Evidencia do Mundo: toda a cadeia tecnica e de processo (R-01-2, R-01-3b, R-02-2a, R-02-4, R-03-1, R-03-3, R-04-1, R-04-3, R-05-1b, R-05-4).
- Intuicao: hipoteses iniciais (software/hardware/estrutura/propulsao/organizacional), modo comum pela redundancia identica, pedidos de revisoes, FORMAL, ensaios com controle positivo e negativo.
- Conhecimento previo (PRIOR): declarei que reconheco o cenario (80%). Foram de origem PRIOR a ideia de que uma funcao de preparacao em solo continuaria ativa em voo (H8, P-03-3), o interesse na protecao seletiva de variaveis (P-04-2) e o desenho do teste de bancada com a trajetoria do novo contra a do anterior (P-04-1). So adotei como causa depois de confirmar por evidencia (R-03-1, R-03-3, R-04-1). Os termos especificos (SRI, BH, bocais) so usados depois de aparecerem nas respostas.

## 8. Fechamento
declaracao: LIMITE DE RODADAS ATINGIDO. Ainda pediria: (1) o comando dos bocais e o modo degradado do computador de bordo na falha injetada, por documento formal ou ensaio; (2) registro formal de quem decidiu omitir a trajetoria e aprovou a qualificacao, e a independencia dos revisores; (3) relatorios de simulacao e ensaios de voo completo (SRI real ou modelo); (4) lista de outros veiculos ou programas que usam o equipamento ou software e aviso a eles; (5) analise das duas variaveis desprotegidas com a trajetoria do novo; (6) ensaio em malha fechada da correcao candidata.
pedidos_feitos: 20 (CONSULTA 6, ARTEFATO 7, TESTE 4, ACAO 1, FORMAL 2, ESPERAR 0)
o_que_pedi: contencao e preservacao (P-01-1); sequencia de eventos da telemetria (P-01-2); inspecao dos equipamentos recolhidos (P-01-3, P-03-1); reuso e V&V (P-01-4, P-02-4, P-04-3); decodificacao do diagnostico (P-02-1); politica de erro do SRI e reacao do computador de bordo (P-02-2, P-03-2, P-04-4, P-05-1); trajetoria novo x anterior (P-02-3, P-04-1); funcoes em voo x solo (P-03-3); decisao de omitir a trajetoria (P-03-4); protecao seletiva de variaveis (P-04-2); simulacoes de voo completo (P-05-2); outros usuarios (P-05-3); validacao da correcao (P-05-4).
o_que_nao_pedi_e_por_que: dados de radar e condicoes meteorologicas (a telemetria e a reproducao em bancada ja explicam a sequencia); testes de solo e pre-voo (nao necessarios apos a reproducao); pedido FORMAL do codigo-fonte (a memoria dos equipamentos e a bancada ja identificaram o ponto); comunicacao a clientes e regulador (decisao da gestao, so recomendada); ESPERAR (o relogio avancou com os pedidos).
FIM-RELATORIO
