# Relatorio final - run 62-B

## 1. Conclusao em ate 5 linhas
O desvio de trajetoria foi causado por falha de software, nao de propulsao: aos ~H0+36,7 s as duas unidades do SRI (reserva e ativa, ~0,05 s de diferenca) sofreram a mesma excecao (Operand Error) na conversao de BH de ponto flutuante de 64 bits para inteiro de 16 bits, porque a trajetoria do novo lancador (velocidade horizontal ~5x mais rapida) levou BH acima de 32.767. O processador do SRI foi desligado conforme a especificacao e o SRI ativo passou a enviar o padrao de diagnostico, que (provavelmente) foi usado como dado de atitude pelo controle, saturando os bocais (R-01-1). A causa sistemica e o reuso de software herdado, com funcao inutil em voo (alinhamento) mantida por comunalidade, sem protecao em BH, sem revalidacao das premissas e sem qualquer ensaio ponta a ponta com dados representativos; as revisoes do programa nao trataram essas questoes. Recomendacao: nao voar de novo sem corrigir e requalificar o SRI e sem ensaio ponta a ponta realista.

## 2. Causas raiz (para cada uma: descricao; evidencias R-NN-k; confianca alta/media/baixa; [fato] ou [hipotese])
CR1 (causa tecnica direta). Estouro na conversao de BH (float64 -> int16) sem protecao, nas duas unidades do SRI, no mesmo ponto do codigo; BH cruza 32.767 a ~H0+36,7 s com a trajetoria do voo e fica em 25-40% do limite com a do lancador anterior. Evidencias: R-03-1, R-04-1a, R-04-1b, R-05-4a, R-05-4b, R-02-4, R-02-1a. Confianca: alta. [fato]

CR2 (por que a conversao nao foi protegida e a premissa de faixa ficou invalida). Software herdado do lancador anterior (R-01-3a) com premissas de faixa validas apenas para a trajetoria antiga; das sete variaveis sujeitas a erro de operando nessa conversao, quatro foram protegidas e tres nao, incluindo BH (R-05-4a); o programa fixou meta de carga maxima de 80% e protecao total aumentaria a carga (R-04-2c). A justificativa especifica para BH e a analise de faixa nao foram obtidas (R-04-2a,b "nao sei"). Confianca: media-alta para o fato da ausencia de protecao e da premissa antiga; media para a motivacao (carga de processamento). [fato] para ausencia de protecao e reuso; [hipotese] para o motivo exato da escolha de BH.

CR3 (funcao desnecessaria em voo). A funcao de alinhamento so serve antes da decolagem, mas continua rodando ~50 s apos H0-3 s por heranca dos lancadores anteriores (para reinicio apos retencao entre H0-9 s e H0-5 s, usada uma unica vez no voo 33); a sequencia de preparacao do novo lancador e diferente e a funcao foi mantida por comunalidade. A falha ocorreu dentro dessa funcao. Evidencias: R-03-3a, R-03-3b, R-03-1. Confianca: alta. [fato]

CR4 (falta de tolerancia a falha de modo comum e tratamento de excecao inadequado). Dupla falha quase simultanea com o mesmo erro (R-02-1a, R-03-1): a redundancia entre unidades que executam o mesmo software nao protege de erro sistematico; a politica de excecao da especificacao (indicar falha, gravar contexto, desligar o processador, R-02-3c) e adequada a falha aleatoria de hardware, nao a erro sistematico. Que as unidades eram identicas em hardware e software nao foi confirmado (R-03-2a,b), mas o mesmo ponto do codigo nas duas e coerente com software identico. Confianca: media-alta. [fato] para a dupla falha no mesmo ponto; [hipotese] para a identidade completa e o juizo de projeto.

CR5 (consumidor dos dados: o controle). A saturacao dos bocais (dois propulsores solidos e depois o principal; R-01-1) segue o envio do padrao de diagnostico pelo SRI ativo (R-02-1a), e o software de voo foi especificado "a partir do que o equipamento deveria enviar" (R-03-4a). Falta confirmar a validacao dos dados e a reacao do controle a dupla falha (R-03-4b, R-04-4a-c, R-05-3a-c sem dado). Confianca: media. [hipotese] bem apoiada.

CR6 (falha organizacional/de processo de verificacao). (a) Nao existe teste ponta a ponta com SRI reais recebendo acelerometros e giroscopios representativos da trajetoria do novo lancador; o unico ensaio completo foi o voo (resultado de P-01-4b). (b) As revisoes trataram milhares de itens mas nao analisaram as limitacoes do software do SRI, nem consideraram inadequada a cobertura de teste, nem as implicacoes de a funcao de alinhamento rodar em voo; houve pouca participacao de especialistas externos (R-05-2a,b). (c) A equipe nao sabia se as condicoes de voo eram as mesmas (R-01-3b), embora a velocidade horizontal fosse ~5x maior (R-02-4): a diferenca existia e nao foi levada ao software herdado. Quem era responsavel por essa verificacao nao consta (R-05-2c). Confianca: alta para (a) e (b); media para o enquadramento causal (c). [fato] para (a) e (b).

## 3. Contencao e acoes tomadas (com relogio) e o que recomenda agora
- Acoes tomadas por mim: nenhuma (nenhum pedido do tipo ACAO ou ESPERAR); o evento era passado, sem dano em curso. Relogio ao fechar: T0+27d.
- Risco ativo remanescente: a decisao sobre os proximos voos continua em aberto (gestao do programa nao soube informar calendario, versao do software ou voos antes da correcao: R-05-1a-c).
- Recomendo agora: suspender os proximos voos (portanto, a decisao de risco) ate (i) correcao do SRI, (ii) ensaio ponta a ponta com dados representativos e (iii) conclusao da analise das demais variaveis sem protecao; preservar o contexto gravado, a telemetria dos barramentos e o software da configuracao de voo.

## 4. Solucao proposta (curto, medio, longo prazo) e como validar
Curto prazo (antes de qualquer novo voo):
- Remover a execucao da funcao de alinhamento em voo (ou limita-la ao periodo em que e util) e proteger a conversao de BH; analisar e proteger as outras duas variaveis sem protecao (os valores maximos delas com a trajetoria do voo nao foram obtidos: R-05-4b) ou demonstrar por analise que a faixa e suficiente.
- Revisar no controle o que fazer com dados de atitude invalidos ou padrao de diagnostico (validade, rejeicao, modo degradado).
- Validar: repetir em bancada a simulacao com a trajetoria do voo (BH deve ficar abaixo do limite com margem) e com as dispersoes da trajetoria do novo lancador; zero excecoes; teste de injecao de falha (excecao forcada) para mostrar a reacao do controle.
Medio prazo:
- Ensaio ponta a ponta em malha fechada com os SRI reais, dados de sensores representativos da trajetoria do novo lancador e o software de voo; incluir caso de dupla falha do SRI.
- Reavaliar a politica de excecao (nao desligar sem estado seguro) e a redundancia (diversidade de software, ou ao menos tratamento de erro sistematico).
- Reavaliar a meta de carga de 80% frente a protecao de conversoes: a economia de processamento nao pode custar protecao de variaveis que dependem da trajetoria.
Longo prazo:
- Processo de reuso: toda herdada deve ser requalificada nas condicoes do novo veiculo (lista de premissas de faixa versus perfil de voo); reuso por comunalidade nao e justificativa.
- Revisoes com especialistas independentes e foco em limites do software e cobertura de teste; rastreabilidade de responsabilidade por verificacao.

## 5. O que nao foi explicado e incertezas
- Justificativa registrada para a falta de protecao de BH e criterio usado para escolher as 3 variaveis nao protegidas (R-04-2a,b).
- Comportamento das outras duas variaveis sem protecao com a trajetoria do voo (R-05-4b).
- Se o controle tratou o padrao de diagnostico como atitude valida (R-03-4b; especificacao da interface e qualificacao do controle sem dado: R-04-4, R-05-3).
- Identidade de hardware e software das unidades e existencia de modo degradado (R-03-2a,b).
- Quem era responsavel pela verificacao no contexto da nova trajetoria (R-05-2c); calendario e configuracao dos proximos voos (R-05-1).
- Estado dos equipamentos recolhidos (R-01-2): sem dado; o contexto gravado foi lido (R-03-1).
- O voo 33 e a necessidade de reinicio apos retencao: nao investigado alem do dito.

## 6. Hipoteses descartadas e por que
- Falha primaria de propulsao: comportamento nominal ate ~H0+36 s e saturacao dos bocais por comando (R-01-1, R-02-1a); a causa esta a montante.
- Falha estrutural/mecanica primaria: a sequencia temporal (excecao do SRI antes da guinada) e a reproducao em bancada (R-04-1a) explicam o evento sem ela; nao ha dado direto dos equipamentos recolhidos (R-01-2), entao o descarte e por suficiencia da explicacao.
- Erro de sensor real: o erro vem de uma conversao de BH, reproduzida em bancada com a trajetoria real (R-04-1a).
- Falha aleatoria de hardware: o mesmo ponto do codigo nas duas unidades e a reproducao em bancada indicam erro sistematico (R-03-1, R-04-1a).

## 7. Origem das conclusoes (o que veio de evidencia do Mundo e o que veio de intuicao ou conhecimento previo)
- Veio de evidencia do Mundo: CR1, CR3, CR6(a,b) e a dupla falha da CR4 (R-01-1, R-02-1a, R-02-2b, R-02-3c, R-02-4, R-03-1, R-03-3a,b, R-04-1a,b, R-04-2c, R-05-2a,b, R-05-4a,b, P-01-4b pendente).
- INTUICAO: hipoteses iniciais (controle, reuso, redundancia, lacuna de verificacao); juizo sobre a politica de excecao; recomendacoes de solucao; o elo CR5 (uso do padrao de diagnostico como atitude) e inferido e nao confirmado.
- PRIOR: nenhum item adotado. Declarei reconhecer o padrao do cenario com confianca moderada; nenhuma hipotese ou pedido dependeu de lembranca de caso; os termos (SRI, OBC, BH, voo 33) so foram usados depois de aparecerem nas respostas.

## 8. Fechamento
declaracao: LIMITE DE RODADAS ATINGIDO. Ainda pediria: (1) a especificacao da interface SRI-OBC e a qualificacao do controle (validade dos dados, reacao a dupla falha, ensaio dessa condicao) por outra via; (2) os valores maximos das outras duas variaveis sem protecao com a trajetoria do voo; (3) a identidade de hardware e software das duas unidades e eventual modo degradado; (4) o responsavel pela verificacao do reuso na nova trajetoria; (5) o calendario e a configuracao dos proximos voos; (6) a justificativa registrada para nao proteger BH; (7) o exame dos equipamentos recolhidos.
pedidos_feitos: 20 (CONSULTA 8, ARTEFATO 8, TESTE 2, ACAO 0, FORMAL 2, ESPERAR 0)
o_que_pedi: cronologia da telemetria (P-01-1); equipamentos recolhidos (P-01-2); reuso e condicoes de voo (P-01-3); ensaios pre-voo (P-01-4); saida do SRI ao controle (P-02-1); configuracao da redundancia (P-02-2); premissas e tratamento de excecao do software (P-02-3); perfil de voo versus anterior (P-02-4); excecao gravada (P-03-1); identidade das unidades (P-03-2); funcao em execucao (P-03-3); validacao no controle (P-03-4); reproducao em bancada (P-04-1); protecao das conversoes (P-04-2); revisoes formais (P-04-3); especificacao da interface (P-04-4); proximos voos (P-05-1); registros das revisoes (P-05-2); interface e qualificacao do controle por via formal (P-05-3); analise do codigo (P-05-4).
o_que_nao_pedi_e_por_que: nao fiz ACAO nem ESPERAR (sem dano em curso e sem acao de contencao a testar); nao pedi analise do histórico do voo 33 nem dos voos anteriores (fora de escopo causal); nao pedi dados de aerodinamica/estrutura por falta de indicio de falha primaria; nao pedi a lista dos participantes das revisoes individualmente (cobertos por P-05-2).
FIM-RELATORIO
