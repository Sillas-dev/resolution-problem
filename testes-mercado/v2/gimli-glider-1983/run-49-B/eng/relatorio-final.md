# Relatorio final - run 49-B

## 1. Conclusao em ate 5 linhas
O voo perdeu os dois motores por esgotamento total de combustivel: ao sair de Montreal havia 10.117 kg a bordo (45% dos 22.300 kg exigidos), por um erro de conversao volume->peso (densidade da ficha do abastecedor sem unidade, em unidade diferente da do plano em kg). Foi uma falha de sistema, nao de um indivíduo: o aviao era o unico tipo da frota em kg, a tarefa do engenheiro de voo nao foi reatribuida, as fichas nao tinham unidade, o treinamento nao cobriu o calculo, a manutencao liberou um aviao com indicadores em branco contra o MEL, e a conferencia da tripulacao era circular. Os alarmes de "bomba" eram tanques vazios. Contencao parcial em vigor; correcao de sistema ordenada (efeito parcial), sem solucao tecnica do processador de indicacao.

## 2. Causas raiz
1. **Quantidade de combustivel insuficiente por erro de conversao de unidade.** Densidade 1,77 (ficha, sem unidade) usada como se fosse kg/L; real 0,803 kg/L. Faltavam 16.131 kg (20.088 L). Evidencias: R-01-3b, R-01-3c, R-02-4a, R-03-1a, R-03-1b, R-01-2a, R-01-4a. Confianca: alta. [fato] (tanques de asa secos, central vazio, combustivel conforme, sem contaminacao).
2. **Perda da barreira de verificacao e de gestao da mudanca (causa raiz organizacional):** 767 unico tipo em kg (R-02-3a); tarefa do engenheiro de voo (registrar e acompanhar a quantidade) nao reatribuida em documento (R-02-3b); treinamento sem exercicio de calculo por vareta em kg (R-02-3c); fichas/formularios padrao da estacao sem unidade e abastecedores nunca avisados (R-04-3c, R-01-3b); sem relatos, comunicados ou analise de risco na introducao (R-03-4a/b/d) e alerta publico sem acao (R-03-4c). Confianca: alta para os fatos individuais, media para o encadeamento como "causa raiz" da empresa. [fato] nos itens citados, [hipotese] na priorizacao.
3. **Falha de barreira tecnica e de liberacao:** indicadores de combustivel em branco; o MEL nao permitia despacho nessa condicao (R-02-2a/b), mas o diario foi assinado como liberacao com restricao (R-02-2b, R-05-3d); o tecnico puxou o disjuntor do canal 2 em Edmonton (R-03-2b) e o supervisor liberou entendendo que os indicadores funcionavam (R-03-2c); a restricao nao foi comunicada integralmente (R-04-2c: nada sobre o disjuntor). No voo do evento os tres indicadores estavam em branco (R-04-2a); hoje o disjuntor esta armado e o canal 2 energizado deixa os indicadores em branco (R-04-4a). Confianca: alta para a cadeia de liberacao; baixa para quem armou o disjuntor e por que os indicadores deixaram de funcionar [hipotese].
4. **Conferencia circular e comunicacao incompleta na cabine:** a conta (x densidade, depois / densidade) fecha seja qual for a unidade; "resultado igual ao exigido" deu falsa confianca (R-04-2d, R-01-3b); passagem entre comandantes incompleta (R-04-2c); valor digitado no FMC (20.400) mostrava combustivel "amplo" apos os alarmes (R-01-4a, R-01-3b). Confianca: alta. [fato] / [hipotese] quanto ao peso relativo.
5. **Fator tecnico recorrente, possivel contribuinte:** o processador do sistema de indicacao tem historico em varias aeronaves e em outros operadores; o fabricante emitiu um boletim (R-04-4d, R-05-2a). Confianca: baixa-media [hipotese]: nao explica o esgotamento de combustivel, so a ausencia da barreira.

## 3. Contencao e acoes tomadas (com relogio) e o que recomenda agora
- T0+0d: retencao por fator comum (origem/lote, manutencao) – sem efeito/dado (R-01-1a/b). Inutil, pois a causa era unidade.
- T0+5d a T0+10d: ordem de verificacao independente antes da partida, unidade escrita em cada numero e segunda pessoa; despacho com indicador inoperante exige dupla checagem (R-02-1a/b). Reducao estimada em ~80% do risco de erro de unidade quando cumprida, adesao estimada 85% em 5 dias. Sem dado sobre aviões com indicadores inoperantes (R-02-1c).
- T0+23d a T0+31d: correcao de sistema pedida (fichas com unidade, aviso aos abastecedores, reatribuicao da tarefa do engenheiro de voo, plausibilidade nao circular, autorizacao do controle de manutencao do dia para despacho com indicadores em branco, registro de quem arma/puxa disjuntor). Resultado: so o item de tarefa explicita teve efeito mensuravel (~30% de reducao, efeito em 2 dias, adesao sem dado) (R-05-1c); os demais "sem efeito observavel" (R-05-1a/b/d).
- Recomendo agora: manter a dupla checagem; confirmar adesao com auditoria por amostra; cobrar da direcao a evidencia de que os formularios das estacoes foram trocados; ate conhecer a causa dos indicadores em branco e o boletim, tratar qualquer aviao do modelo com indicadores em branco como nao despachavel.

## 4. Solucao proposta (curto, medio, longo prazo) e como validar
- **Curto (dias):** ordem de verificacao independente em vigor; treinamento-relampago de calculo por vareta em kg com exercicio; fichas das estacoes com unidade impressa e aviso formal aos abastecedores; proibir despacho com indicadores em branco (MEL) e exigir autorizacao do controle de manutencao do dia; etiqueta/disjuntor com registro de quem manipulou.
- **Medio (semanas):** reatribuir por escrito a tarefa do engenheiro de voo; checagem de plausibilidade nao circular (comparar combustivel calculado com consumo previsto e com a quantidade que o computador de voo recebe; recusar partida se nao cobrir o plano); obter e aplicar o boletim do fabricante; ensaio de bancada do processador; verificar todos os avioes do modelo.
- **Longo (meses):** gestao de mudanca formal para qualquer introducao de tipo/unidade; sistema de relatos e canal para alertas externos (inclusive publicos); revisao de treinamento; comunicacao de passagem de turno estruturada; eventual padronizacao de unidades da frota.
- **Validacao:** auditoria por amostra de partidas (adesao >= 95%) e cruzamento entre quantidade a bordo e plano; simulacoes de erro de unidade em treinamento; relato de quase-erros; indicadores de combustivel funcionando em toda a frota ou despacho barrado.

## 5. O que nao foi explicado e incertezas
- Por que os indicadores estavam em branco no dia do voo (em Edmonton voltaram com o canal 1; em Montreal estavam em branco; hoje o disjuntor esta armado). Quem armou o disjuntor e quando: sem dado (R-04-1, R-05-3, R-05-4).
- Conteudo e prazo do boletim do fabricante, se a companhia o recebeu/cumpriu: sem dado (R-05-2).
- Estado do processador: sem ensaio disponivel (R-05-4).
- Adesao real as ordens e a existencia/estado de outros avioes com indicadores em branco: sem dado (R-02-1c, R-05-1c).
- Nao esta claro quem sugeriu o calculo por vareta nem a unidade mental de cada piloto (R-04-2b/d).
- Nao exploramos a resposta de emergencia e o planeio (alarmes interpretados como bomba, bomba esquerda desligada, RAT, instrumentos reduzidos): nao e causa do apagao.
- Nao houve resposta sobre o que a tripulacao tentou para recuperar os motores (R-01-4c).

## 6. Hipoteses descartadas e por que
- Contaminacao do combustivel / gelo / cinza: refutada; combustivel dos caminhoes Jet A-1 dentro da especificacao e sem agua (R-03-1b), tanques secos (R-03-1a).
- Falha de bomba isolada ou do computador de voo (interpretacao da tripulacao): descartada; os alarmes ocorreram com os tanques secos e o computador mostrava valor digitado (R-01-4a/b, R-03-1a).
- Fator comum por origem/lote do combustivel ou tarefa de manutencao nos motores: descartada (R-03-1b, R-02-4a).
- Erro individual isolado dos pilotos: nao sustentado; as falhas de barreira sao multiplas e anteriores.

## 7. Origem das conclusoes (o que veio de evidencia do Mundo e o que veio de intuicao ou conhecimento previo)
- Evidencia do Mundo: todas as cifras, a aritmetica da conversao, o estado dos tanques e do combustivel, o historico do diario, as respostas da cabine, da manutencao, do treinamento e dos abastecedores, e o historico do processador.
- Intuicao: hipoteses iniciais (combustivel, ambiente, falha comum, manutencao, tripulacao); a ideia de que 1,77 e ~2,2 x 0,803 (outra unidade de peso); a ideia de que a conferencia era circular; as acoes de contencao e a lista de solucao.
- Conhecimento previo (PRIOR): nenhum caso especifico foi adotado como causa; declarei reconhecer o cenario com baixa confianca e derivei tudo de evidencia.
- Um jornal noticiou "erros de conversao metrica" no intervalo; tratei como pista e nao como prova, e a confirmei por calculo e por tanques secos.

## 8. Fechamento
declaracao: LIMITE DE RODADAS ATINGIDO. Ainda pediria: (a) conteudo e prazo do boletim do fabricante e quando a companhia o recebeu; (b) quem armou o disjuntor do canal 2 e quando, com registros de acesso/ordens de servico entre 23/jul e a partida de Montreal; (c) ensaio de bancada do processador (ambos os canais); (d) linhas de alimentacao e residuo dos tanques; (e) estado dos indicadores e adesao a ordem em todos os avioes do modelo; (f) relatos de seguranca de quase-erros de unidade em outras estacoes e a analise de risco da introducao do tipo (obtida: nenhum dado); (g) o que a tripulacao tentou para recuperar os motores e as decisoes no planeio.
pedidos_feitos: 20 (CONSULTA 7, ARTEFATO 7, TESTE 3, ACAO 3, FORMAL 0, ESPERAR 0)
o_que_pedi:
- Contencao de frota: P-01-1, P-02-1, P-05-1
- Linha do tempo dos gravadores: P-01-2
- Registros de manutencao e preparo do voo: P-01-3
- Relato da tripulacao: P-01-4
- Condicao de despacho (MEL) e estado do disjuntor: P-02-2
- Unidades, quem converte, treinamento: P-02-3
- Calculo independente do combustivel: P-02-4
- Tanques e combustivel apos o pouso: P-03-1
- Manutencao que liberou a aeronave: P-03-2
- Voos anteriores: P-03-3
- Relatos de seguranca e analise de risco: P-03-4
- Estado dos indicadores em Montreal, tripulacao em Montreal e abastecedores: P-04-1, P-04-2, P-04-3
- Processador e disjuntores, historico de falhas: P-04-4
- Boletim do fabricante: P-05-2
- Diario e ordens entre 23/jul e a partida: P-05-3
- Ensaio de bancada do processador: P-05-4
o_que_nao_pedi_e_por_que:
- Resposta de emergencia e planeio (nao e causa do apagao; sem tempo/rodadas).
- Autoridade reguladora e fiscalizacao (so entrou como registro em P-03-4d).
- Perfil e jornada dos pilotos, fadiga e pressao de horario (evidencia nao apontava para isso).
- Ficha de outros aeroportos e outros voos (so indiretamente em P-04-3).
- Verificacao do FMC como barreira (sistema de computador de voo) alem do valor digitado.
FIM-RELATORIO
