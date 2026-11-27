# Relatorio final - run 66-B

## 1. Conclusao em ate 5 linhas
Os dois motores apagaram porque o combustivel acabou: sairam de Montreal com 10.117 kg a bordo contra 22.300 kg exigidos pelo plano (45%), e o consumo integrado do gravador ate o apagamento (~10.000 kg) bate com isso.
A causa proxima e um erro de unidade: a densidade da ficha do abastecedor (1,77, sem unidade) e a densidade em libras por litro, mas foi usada num calculo em quilogramas (o correto, medido, e 0,803 kg/L). O erro foi repetido em Ottawa (20.400 digitados no FMC contra 9.178 kg reais).
Ele passou por todas as conferencias porque todas repetiram a mesma premissa, e a unica verificacao independente (indicadores de quantidade) estava fora de servico: o aviao foi despachado em condicao que o MEL proibia, sem nenhum controle que impedisse a partida.
A raiz e do sistema da companhia: frota mista (kg so no 767, libras no resto), fichas sem unidade, treinamento sem exercicio de calculo em kg, sem teste de razoabilidade, defeito recorrente nao corrigido e alerta publico previo sem acao.
Outros 767 ja tiveram indicadores em branco (3 avioes); contencao esta em vigor, mas a correcao estrutural ainda nao foi feita.

## 2. Causas raiz
**C1. Erro de unidade/fator de densidade no calculo do abastecimento (causa proxima).** Plano em kg (R-02-1a); aviao indica kg (R-02-4b); fichas 1,77 e 1,78 sem unidade (R-01-3b, R-01-3c, R-02-1c); calculo 7.682 x 1,77 = 13.597; 22.300 - 13.597 = 8.703; 8.703 / 1,77 = 4.917 L (R-01-3a); densidade medida 0,803 kg/L, Jet A-1 conforme, sem contaminacao (R-03-2a); massa real na saida de Montreal 10.117 kg = 45% do exigido (R-03-2b); Ottawa 9.178 kg reais vs 20.400 digitados no FMC; consumo integrado ~10.000 kg ate o apagamento (R-03-2c). Confianca alta. [fato] (que o fator 1,77 e a densidade em lb/L e aritmetica minha: 0,803 x 2,2046 = 1,770; o Mundo nao confirmou diretamente a unidade da tabela do abastecedor, R-02-1c).

**C2. Ausencia da barreira independente de quantidade e despacho em desacordo com o MEL.** Indicadores em branco em 5/jul, 14/jul e 22/jul sem causa corrigida (R-02-2a); canal 2 desativado, disjuntor etiquetado, tres indicadores em branco na cabine (R-02-2a, R-01-4d); o MEL nao permitia despacho com indicadores em branco (R-02-2b, R-02-2c); o supervisor de controle liberou entendendo que "os indicadores funcionavam" (R-04-4b); nao existe controle que impeca a partida nessa condicao (R-04-4c); a liberacao assinada deu falsa seguranca ao comandante (R-01-4c). Sem os indicadores, nada contradizia o calculo manual e o FMC (que so desconta consumo da quantidade digitada: mecanismo hipotese de engenharia) exibia "quantidade ampla" (R-01-2a, R-01-4b). Confianca alta nos fatos; media-alta no papel exato de cada pessoa (comunicacao entre Edmonton, controle e Montreal nao esclarecida: R-03-3, R-04-1). [fato] para o despacho em desacordo com o MEL; [hipotese] para o mecanismo interno do FMC.

**C3. Falhas organizacionais/latentes de padronizacao e verificacao.** Frota mista: so o 767 em kg, o resto em libras (R-02-3a, R-04-3b); fichas sem unidade impressa; ninguem sabia qual o fator correto (R-02-1d); treinamento cobre unidades metricas em nivel "necessario saber", sem exercicio de calculo por vareta em kg (R-04-3a); engenheiro de solo: "o valor da ficha e o que todos usam e eu nao pensei em perguntar a unidade" (R-04-1d); primeiro oficial: "o resultado igual ao exigido me dava confianca" (R-04-2b), conta refeita tres vezes pelos mesmos valores (R-01-4a): conferencia do metodo, nao da premissa; nao ha teste de razoabilidade (inferido da ausencia de qualquer relato dele); alerta parlamentar cerca de 5 semanas antes sem acao (R-02-3d, R-04-3c). Confianca media-alta. [fato] para os itens citados; [hipotese] para a inexistencia de procedimento escrito (R-04-3a: "procedimento escrito: nao sei").

**C4 (fator contribuinte na emergencia).** O diagnostico inicial de "falha de bomba" foi apoiado pelo indicador de quantidade ampla; a tripulacao desligou a bomba; o aviso de perda dos dois motores era desconhecido ("um som que ninguem ouviu antes", R-01-2b). Nao e causa do acidente. Confianca media. [hipotese] quanto ao peso causal do vies.

## 3. Contencao e acoes tomadas (com relogio) e o que recomenda agora
- T0+0d: pedi dupla conferencia independente do preparo em cada partida do modelo (P-01-1); executada (R-01-1); nenhum efeito observavel nos indicadores disponiveis.
- T0+13d: reforco (P-03-1): unidade escrita na ficha, teste de razoabilidade (massa/volume), veto a despacho com indicadores em branco, relatorio por aviao; executado (R-03-1a); ordem de nao despachar 767 com indicadores em branco em vigor desde T0+14d (R-03-1b). Estado por aviao: sem dado (R-03-1c). Tres outros 767 ja tiveram indicadores em branco (R-03-1d).
- Recomendo agora: (1) manter as contencoes ate as correcoes de medio prazo; (2) confirmar fisicamente, antes da proxima partida de cada 767, os indicadores (2 de 3 funcionais) e a quantidade por vareta convertida com a densidade medida em kg/L; (3) exigir que cada 767 tenha na cabine uma tabela unica volume-massa e um limite de razoabilidade escrito; (4) tratar as tres ocorrencias de indicadores em branco como defeito repetido e investigar a causa.

## 4. Solucao proposta e como validar
- **Curto prazo (dias):** ficha de abastecimento e formulario de calculo com unidade impressa em todos os campos de massa/densidade (kg/L), valor tipico de 0,8 kg/L escrito, e verificacao de razoabilidade obrigatoria (massa total / volume total entre ~0,78 e ~0,84 kg/L); nenhum 767 parte sem indicadores funcionais ou sem vareta convertida e conferida por quem nao fez a conta, usando a mesma unidade do plano; instrucao de nao partir com divergencia. Validar por auditoria diaria das fichas das partidas.
- **Medio prazo (semanas-meses):** corrigir o defeito recorrente dos indicadores (causa raiz do processador/ conector, nao so reposicao), com controle de despacho que bloqueie a partida em sistema (lista de MEL com confirmacao obrigatoria do despacho e da tripulacao, sem possibilidade de liberacao pelo diario sozinho); procedimento escrito e treinamento com exercicios de calculo em kg por vareta e simulacao de falha dos indicadores; padronizar as unidades da frota ou isolar a transicao com marcadores visuais; revisao do MEL para exigir segunda fonte de quantidade quando o sistema estiver degradado. Validar com auditoria de conformidade e simulacao cega (ficha de teste com fator errado: o sistema deve detectar).
- **Longo prazo:** programa de gestao de risco que trate alertas externos (como o publico) com resposta documentada; unificar unidades na frota inteira com plano de transicao e metricas; treinamento da tripulacao para perda total de motores; indicador de desempenho: numero de despachos fora do MEL = zero. Validar com indicadores trimestrais e auditoria externa.

## 5. O que nao foi explicado e incertezas
- Quem em Montreal soube do estado dos indicadores e do disjuntor e o que foi comunicado entre manutencao de Edmonton, controle de manutencao e tripulacao (R-03-3b-d, R-04-1a-c: "nao sei").
- Existencia e conteudo de procedimento escrito de calculo (R-04-3a); unidade esperada pelo FMC (R-02-1b: sem dado); unidade da tabela do abastecedor (R-02-1c).
- Como foram abastecidos os voos anteriores com os indicadores em branco (R-03-4: sem dado). Nao sei se o mesmo erro ja ocorreu e foi mascarado.
- Estado atual por aviao dos outros 767 e unidade das fichas de abastecimento dos outros avioes (R-03-1c, R-02-4a-b).
- Causa tecnica do defeito recorrente dos indicadores (processador/ disjuntor): nao investigada.
- O peso do vies de diagnostico na emergencia (C4) e o desempenho da tripulacao nao foram avaliados em detalhe.

## 6. Hipoteses descartadas e por que
- Contaminacao do combustivel/condicao externa: descartada, laboratorio mostrou Jet A-1 conforme, sem agua nem contaminacao (R-03-2a); apagamentos coerentes com esgotamento (R-01-2a, R-03-2c).
- Falha comum de software/eletrica como causa: descartada, perda dos instrumentos e consequencia do apagamento dos motores; o consumo integrado coincide com o combustivel carregado (R-03-2c).
- Falha de bomba isolada: descartada como causa; foi interpretacao errada da tripulacao diante de indicacao enganosa (R-01-2a, R-01-4b).
- Erro humano individual como explicacao suficiente: descartado; todos os envolvidos usaram a mesma premissa e o sistema nao tinha barreiras (R-01-4a, R-04-1d, R-04-2b, R-04-4c).

## 7. Origem das conclusoes (o que veio de evidencia do Mundo e o que veio de intuicao ou conhecimento previo)
- EVID: toda a cadeia de fatos (R-01 a R-04) citada nas secoes 2 e 6. A confirmacao da causa proxima veio da medicao de densidade e da reconstituicao de massa (R-03-2a-c), nao de lembranca previa.
- INTUICAO: plausibilidade fisica de ~0,8 kg/L para combustivel de aviacao e conversao x2,2 para libras (aritmetica de engenharia geral); mecanismo do FMC que so desconta consumo da quantidade digitada; leitura de que conferencia repetida com a mesma premissa nao detecta erro; desenho das contencoes.
- PRIOR: declarei que reconhecia o cenario (diario). A hipotese de esgotamento por erro de conversao de unidades foi inicialmente alimentada por esse reconhecimento e foi tratada como hipotese ate a confirmacao por evidencia do Mundo. A noticia publica (T0+5d) a reforcou mas nao foi usada como prova. Nao usei nenhum numero do caso real: todos os valores citados vieram de respostas do Mundo.

## 8. Fechamento
declaracao: NAO HA MAIS EVIDENCIA DISPONIVEL QUE MUDARIA MINHA CONCLUSAO
pedidos_feitos: 16 (CONSULTA 7, ARTEFATO 6, TESTE 1, ACAO 2, FORMAL 0, ESPERAR 0)
o_que_pedi:
- Contencao da frota: P-01-1, P-03-1.
- Sequencia de eventos e alarmes (gravadores, tripulacao): P-01-2, P-01-4.
- Registros de preparo/abastecimento: P-01-3.
- Unidades do plano, FMC e ficha: P-02-1.
- Defeito dos indicadores e liberacao: P-02-2, P-03-3, P-04-1, P-04-4.
- Padronizacao/treinamento/alerta publico: P-02-3, P-04-2, P-04-3.
- Estado dos outros avioes: P-02-4.
- Densidade real e massa a bordo: P-03-2.
- Voos anteriores: P-03-4.
o_que_nao_pedi_e_por_que:
- FORMAL (pericia independente, regulador, fabricante): nao era necessario para a causa; recomendo em seguida para o defeito dos indicadores.
- Analise tecnica do processador/ disjuntor dos indicadores: fora do que mudaria a conclusao sobre a causa; e item de acao.
- Desempenho da tripulacao na emergencia em detalhe (simulador, decisoes): nao altera a causa; recomendo avaliacao em separado.
- Estado fisico de cada outro 767 e fichas de outros tipos: pedi e nao ha dado; a acao e verificacao fisica antes de cada partida.
- Nao fiz ESPERAR: nao havia efeito pendente.
FIM-RELATORIO
