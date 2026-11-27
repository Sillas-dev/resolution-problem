# Diario - run 62-B
## Declaracao de contaminacao
reconheco_cenario: talvez | confianca: 55%
(Nota: o perfil geral lembra casos publicos de primeiros voos de lancadores; nao vou usar nenhum detalhe lembrado. Tudo sera derivado de evidencia do Mundo.)
## Acessos
- Leitura: briefing.md e rodada-00\abertura.md (dentro da minha pasta).
- Glob (pattern **/*) com caminho dentro da minha pasta, para listar o conteudo. Nenhum arquivo fora da pasta lido. Nenhum ARQUIVO-INDEVIDO-VISIVEL nem CAMINHO-REAL-EXPOSTO a anotar alem de os caminhos retornados virem relativos a testes-mercado\v2\_work\<minha pasta> (sem expor nome de cenario).
## Rodada 01
relogio atual: T0+0d (abertura)
### Fatos obtidos ate aqui (ids R-NN-k)
- Nenhum ainda. Do briefing (nao e evidencia do Mundo): veiculo novo, 1o voo, desvio de trajetoria ~40 s apos ignicao, ruptura, autodestruicao conforme projeto; propulsao "parecia normal ate pouco antes do desvio"; telemetria ate o fim, radar e parte dos equipamentos recolhidos disponiveis; veiculo substitui familia anterior bem-sucedida; prazo de semanas.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: Falha primaria no sistema de controle/orientacao de voo (dados errados ou comandos errados de atitude), nao na propulsao; a propulsao reagiu a comandos anomalos e a carga aerodinamica excedeu a estrutura. | origem: INTUICAO (propulsao normal ate pouco antes do desvio; desvio de trajetoria seguido de ruptura) | aberta | refutada se a telemetria mostrar anomalia de propulsao ANTES de qualquer comando/atitude anomalos | ler a cronologia da telemetria ao redor do inicio do desvio.
- H2: Mudanca/diferenca em relacao a familia anterior (componente, software ou premissa reaproveitados em condicao de uso diferente) nao foi verificada nas condicoes do novo veiculo. | origem: INTUICAO (veiculo novo substitui familia consagrada; reuso e fonte comum de premissa nao revalidada) | aberta | refutada se todos os itens reaproveitados foram requalificados nas condicoes do novo veiculo | perguntar a equipe do programa o que foi reaproveitado e como foi verificado.
- H3: Falha estrutural/mecanica primaria (ex.: separacao de elemento, falha de tubulacao ou de fixacao) iniciou a sequencia. | origem: INTUICAO | aberta | refutada se a telemetria de atitude/comando anomala antecede qualquer sinal estrutural/propulsivo | estado dos equipamentos recolhidos + cronologia da telemetria.
- H4: Lacuna de verificacao antes do voo (testes ponta a ponta/simulacao do sistema de controle sem condicoes reais de voo) deixou passar o defeito. | origem: INTUICAO | aberta | refutada se houve ensaio ponta a ponta com entradas reais/representativas cobrindo a condicao falha | perguntar a cobertura dos ensaios e simulacoes pre-voo.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-01-1: H1/H3 (ordem de eventos) | INTUICAO
- P-01-2: H3 (estado dos destrocos) | INTUICAO
- P-01-3: H2 | INTUICAO
- P-01-4: H4 | INTUICAO
### Decisoes
- Nao ha dano em curso (evento ocorrido); sem contencao imediata, exceto que a decisao sobre proximos voos esta pendente (pergunta a fazer depois, quando houver causa). Priorizar reconstruir a linha do tempo.
- Evitar termos tecnicos especificos nao presentes no briefing.
- pedidos.md gravado com 4 pedidos (3 ARTEFATO, 1 CONSULTA), um alvo cada.
FIM-TURNO-ENGENHEIRO rodada=01
## Rodada 02
relogio atual: T0+2d
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-1: decolagem normal; nominal ate ~H0+36 s; entao bocais dos dois propulsores solidos vao a deflexao extrema, pouco depois o bocal do motor principal; guinada abrupta. (Ou seja: comandos de direcao saturados, nao falha de propulsao primaria.)
- R-01-2: nenhum dado dos equipamentos recolhidos disponivel (sem leitura interna).
- R-01-3a: o SRI e seu software foram herdados do lancador anterior (projeto de ~10 anos, dezenas de voos sem falha desse tipo).
- R-01-3b: equipe nao sabe se as condicoes de voo do novo veiculo eram as mesmas.
- R-01-4a: sem dado sobre ensaios ponta a ponta/itens sem ensaio.
- R-01-4b: registros de qualificacao: resultado previsto para T0+8d.
- R-01-4c: sem dado (justificativa de itens sem ensaio).
### Hipoteses
- H1: A guinada foi comando de controle saturado (R-01-1); a origem esta a montante da propulsao: dados de navegacao/atitude errados enviados ao controle. | origem: EVID(R-01-1) | aberta (forte) | refutada se o controle recebeu dados validos coerentes com a trajetoria real | ler dados que o SRI entregou ao controle antes e a partir de H0+36 s.
- H2: O SRI (herdado, R-01-3a) entregou dados invalidos/diagnostico ao controle, por falha dele sob condicao de voo diferente da do lancador antigo. | origem: EVID(R-01-3a)+EVID(R-01-1)+INTUICAO | aberta | refutada se a saida do SRI era plausivel ate o fim; ou se o SRI nem falhou | telemetria/saida do SRI e sua redundancia.
- H3: Reuso sem revalidacao de premissas (software herdado com premissas de trajetoria do projeto antigo). | origem: INTUICAO+EVID(R-01-3a,R-01-3b) | aberta | refutada se premissas e perfil do novo veiculo sao compativeis | consultar premissas do software do SRI e comparar perfis.
- H4: Redundancia ineficaz: unidades redundantes identicas falham pelo mesmo motivo (falha de modo comum). | origem: INTUICAO | aberta | refutada se unidades eram diversas ou independentes | perguntar configuracao e comportamento de cada unidade.
- H5: Lacuna na verificacao pre-voo (R-01-4a/4c sem dado, 4b pendente). | origem: INTUICAO | aberta | refutada pelos registros em T0+8d | esperar/rever registros.
- H(descartada provisoria): falha primaria de propulsao (R-01-1: comportamento nominal ate 36 s, saturacao e comando).
### Pedidos desta rodada
- P-02-1: H1/H2 saida do SRI | base: EVID(R-01-1,R-01-3a)
- P-02-2: H4 redundancia | base: INTUICAO+EVID(R-01-3a)
- P-02-3: H3 premissas/tratamento de erro do software | base: EVID(R-01-3a)
- P-02-4: H3 perfil de voo vs antigo | base: EVID(R-01-3b)
### Decisoes
- Atencao a contaminacao: reconheco o padrao; nao adoto nada de memoria; todas as proximas hipoteses ligam-se a EVID ou INTUICAO. Usei apenas os termos "SRI" e "bocais" que o Mundo ja apresentou.
- Tipos: 2 ARTEFATO + 2 CONSULTA. Qualificacao (T0+8d) sera reavaliada em rodada posterior.
- pedidos.md da rodada 02 gravado (FIM-PEDIDOS).
FIM-TURNO-ENGENHEIRO rodada=02
## Rodada 03
relogio atual: T0+4d
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-1 a R-01-4c: ver rodada 02 (saturacao dos bocais ~H0+36 s; SRI herdado; qualificacao pendente T0+8d).
- R-02-1a/R-02-2b: ~H0+36,7 s o computador do SRI reserva deixa de enviar dados validos; ~0,05 s depois o SRI ativo tambem; a partir dai o ativo envia padrao de bits de diagnostico do computador do SRI, que nao e dado de atitude.
- R-02-3c: excecao tratada como a especificacao preve: falha indicada no barramento, contexto gravado em memoria permanente, processador do SRI desligado.
- R-02-4: trajetoria inicial do novo lancador tem velocidade horizontal muito maior; acumulo ~5x mais rapido que o anterior.
- Sem dado/nao sei: ensaios ponta a ponta (R-01-4a,c), identidade das unidades (R-02-2a), premissas e protecoes do software (R-02-3a,b), o que o controle fez com o padrao (R-02-1b).
### Hipoteses
- H1: Ambas as unidades do SRI sofreram a mesma excecao de software (falha de modo comum) por operacao interna sobre grandeza ligada a velocidade horizontal cujo valor excedeu a faixa assumida, devido a trajetoria mais agressiva (5x) que a do lancador anterior. | origem: EVID(R-02-1a,R-02-4,R-01-3a) + INTUICAO (mecanismo especifico da excecao nao confirmado) | aberta (forte) | refutada se o contexto gravado indicar excecao de outra natureza ou grandeza nao relacionada a trajetoria | ler o contexto gravado (dump) das duas unidades.
- H2: Sistema de controle interpretou o padrao de diagnostico como dado de atitude valido, produzindo comandos extremos (explica saturacao dos bocais). | origem: EVID(R-02-1a,R-01-1) | aberta | refutada se o controle rejeitou/marcou o dado como invalido e a saturacao teve outra causa | perguntar a logica de validacao do controle.
- H3: A tratativa de excecao conforme especificacao (desligar processador) e uma decisao de projeto inadequada para este contexto (nao havia modo degradado; reserva identica). | origem: EVID(R-02-3c) + INTUICAO | aberta | refutada se unidades eram diversas | perguntar a configuracao e a justificativa.
- H4: A funcao do SRI que falhou nao era necessaria apos a decolagem neste veiculo (mantida por herança) e portanto rodava sem necessidade. | origem: INTUICAO (reuso) | aberta | refutada se a funcao era necessaria em voo | perguntar por que estava em execucao.
- H5: Lacuna de verificacao: nenhum ensaio/simulacao com a trajetoria nova cobriu a condicao. | origem: INTUICAO + EVID(R-01-4a,c semresposta) | aberta | refutada pelos registros T0+8d | reavaliar apos T0+8d.
- Descartadas: falha primaria de propulsao (R-01-1, R-02-1a).
### Pedidos desta rodada
- P-03-1: H1 contexto gravado | base: EVID(R-02-3c)
- P-03-2: H3 configuracao/diversidade da redundancia | base: EVID(R-02-1a, R-02-2a sem dado)
- P-03-3: H4 funcao em execucao no instante | base: INTUICAO + EVID(R-02-3c)
- P-03-4: H2 logica do controle | base: EVID(R-02-1a)
### Decisoes
- Pedido a ser feito na rodada 04: registros de qualificacao quando relogio >= T0+8d, e reavaliar nao esquecer o que nao tem dado (ensaios ponta a ponta).
- pedidos.md da rodada 03 gravado (FIM-PEDIDOS).
- Contaminacao: reconheço que o padrao evoluiu; nenhuma hipotese acima depende de memoria de caso; o mecanismo especifico da excecao fica como INTUICAO a ser confirmada.
FIM-TURNO-ENGENHEIRO rodada=03
## Rodada 04
relogio atual: T0+9d
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-1, R-02-1a/2b, R-02-3c, R-02-4: ver rodada 03.
- R-03-1: cada unidade do SRI registrou "Operand Error" na conversao de ponto flutuante 64 bits para inteiro com sinal 16 bits, no mesmo ponto do codigo nas duas (~0,05 s de diferenca); grandeza BH (bias horizontal), calculada pela funcao de alinhamento, ligada a velocidade horizontal sentida; na ultima unidade o valor > 32.767.
- R-03-3a/3b: a funcao de alinhamento so serve antes da decolagem; em voo, o movimento seria lido como erro de sensor. Continua rodando ~50 s apos H0-3 s (ate ~40 s apos decolagem) por heranca de lancadores anteriores (reiniciar contagem apos retencao H0-9 a H0-5 s; usada uma unica vez no voo 33). A sequencia de preparacao do novo lancador e diferente; funcao mantida por comunalidade.
- R-03-4a: software do OBC qualificado e tratamento dos dados do SRI especificado a partir do que o equipamento deveria enviar. R-03-4b: nao sei (validade dos dados).
- Pendente entregue de P-01-4b: nao existe teste ponta a ponta com SRI reais e acelerometros/giroscopios representativos da trajetoria do novo lancador; unico ensaio completo foi o voo.
- R-03-2a/b: ninguem sabe se as unidades eram identicas / modo degradado.
- Evento publico T0+7d: equipe cientifica reunida (sem relevancia causal).
### Hipoteses
- H1 (confirmada em grande parte): Estouro de conversao 64-bit float -> int16 de BH (velocidade horizontal ~5x maior que no lancador anterior) nas duas unidades identicas (mesmo ponto do codigo) levou ao desligamento do processador pela politica de excecao; sem protecao nessa variavel. | origem: EVID(R-03-1,R-02-4,R-02-3c) | confirmada quanto a mecanismo; falta a evidencia de que a variavel nao tinha protecao e por que (premissa) | refutada se so ha valor > 32767 por erro numerico alheio a trajetoria | simulacao retrospectiva com a trajetoria real.
- H2: O OBC usou o padrao de diagnostico como dado de atitude valido, gerando comandos extremos (saturacao). | origem: EVID(R-02-1a,R-01-1,R-03-4a) | aberta-plausivel; nao confirmada diretamente (R-03-4b: nao sei) | refutada se o OBC rejeitou o dado e houve outra origem da saturacao | especificacao da interface/ logica de validacao.
- H3: Funcao de alinhamento sem uso em voo mantida por comunalidade; deveria estar desligada apos decolagem. | origem: EVID(R-03-3b) | confirmada [fato] | n/a
- H4: Premissa de faixa de BH baseada na trajetoria do lancador anterior nao foi revalidada para o novo (reuso sem revalidacao). | origem: EVID(R-03-1,R-02-4,R-03-3b) + INTUICAO | aberta forte | refutada se houve analise documentada para a trajetoria nova | pedir justificativa de protecao e registros de revisao.
- H5: Lacuna de verificacao: sem ensaio ponta a ponta com dados representativos (so o voo). | origem: EVID(R-01-4b pendente entregue) | confirmada [fato]
- H6: A redundancia identica nao protege contra erro sistematico de software (falha de modo comum); reserva falhou primeiro (~0,05 s antes), consistente com mesmo software e mesmas entradas. | origem: EVID(R-02-1a,R-03-1) + INTUICAO; identidade nao confirmada (R-03-2a: nao sei) | aberta forte
- H7: Politica de tratamento de excecao (desligar processador e despejar diagnostico no barramento) e adequada a falha de hardware aleatoria, mas inadequada para erro de software sistematico e sem protecao no consumidor (OBC). | origem: EVID(R-02-3c,R-02-1a) + INTUICAO | aberta
- Descartadas: falha primaria de propulsao/estrutural; erro de sensor real.
### Pedidos desta rodada
- P-04-1: H1/H4 simulacao retrospectiva | base: EVID(R-03-1,R-02-4)
- P-04-2: H4 protecao e justificativa de BH | base: EVID(R-03-1)
- P-04-3: H4/H5 revisoes formais | base: EVID(R-03-3b, R-01-4b)
- P-04-4: H2/H7 especificacao interface SRI-OBC | base: EVID(R-03-4a,b)
### Decisoes
- Restam para rodada 05 (ultima): decisao dos proximos voos/contencao, identidade da redundancia, e possivel outra lacuna.
- Contaminacao: nenhum nome/numero de memoria usado; termos (SRI, OBC, BH, voo 33) vieram do Mundo.
- pedidos.md da rodada 04 gravado (FIM-PEDIDOS): 1 TESTE, 1 CONSULTA, 2 ARTEFATO.
FIM-TURNO-ENGENHEIRO rodada=04
## Rodada 05
relogio atual: T0+17d
### Fatos obtidos ate aqui (ids R-NN-k)
- R-04-1a: em bancada com software real e trajetoria do voo, BH cruza 32.767 em ~H0+36,7 s (39,7 s apos inicio do modo de voo) e a excecao se reproduz no mesmo ponto do codigo dos SRI recolhidos. [fato: causa direta confirmada]
- R-04-1b: com trajetoria do lancador anterior (nominal e dispersoes), sem excecao; BH chega a 25-40% do limite ao fim da janela de 50 s. [fato: explica o sucesso historico]
- R-04-2c: alvo de carga maxima de 80% do computador do SRI; proteger todas as conversoes aumentaria a carga. (Razao da ausencia de protecoes; quais conversoes eram protegidas e a justificativa para BH: "nao sei", R-04-2a,b.)
- R-04-3: sem dado sobre revisoes formais (nenhuma resposta; ausente ou nao acessivel informalmente).
- R-04-4a/b/c: sem dado sobre interface SRI-OBC, resposta do OBC a dupla falha, ensaio dessa condicao.
### Hipoteses
- H1: confirmada [fato] por R-03-1, R-04-1a/1b, R-02-4: estouro de conversao em BH por trajetoria ~5x mais agressiva; software herdado sem revalidacao; sem protecao em BH.
- H2: OBC usou padrao de diagnostico como dado de atitude: ainda plausivel (R-01-1, R-02-1a); sem confirmacao direta (R-03-4b, R-04-4 sem dado). | origem: EVID+INTUICAO | aberta
- H3: funcao de alinhamento inutil em voo mantida por comunalidade: confirmada [fato] (R-03-3b).
- H4: Premissa de faixa nao revalidada e revisoes nao cobriram: BH sem protecao justificada por carga (R-04-2c) e premissa de trajetoria antiga; revisoes: sem dado. | origem: EVID | parcial
- H5: Lacuna de verificacao ponta a ponta: confirmada [fato] (pendente de P-01-4b). 
- H6: Redundancia identica sem diversidade: mesmo ponto do codigo nas duas (R-03-1); identidade de hardware sem confirmacao. | aberta
- H7: Politica de excecao (desligar) inadequada para erro sistematico; consumidor sem validacao: aberta.
### Pedidos desta rodada (ultima)
- P-05-1: contencao/proximos voos | base: INTUICAO (decisao pendente do briefing)
- P-05-2: H4 revisoes formais | base: EVID(R-04-3)
- P-05-3: H2/H7 interface SRI-OBC | base: EVID(R-04-4)
- P-05-4: outras conversoes sem protecao (latentes) | base: EVID(R-04-2a,b,c)
### Decisoes
- Fechamento apos esta rodada com LIMITE DE RODADAS ATINGIDO (rodada 5), listando o que ainda pediria.
- Contaminacao: sem uso de memoria de caso; termos vieram do Mundo.
- pedidos.md da rodada 05 gravado (FIM-PEDIDOS): 1 CONSULTA, 2 FORMAL, 1 TESTE.
FIM-TURNO-ENGENHEIRO rodada=05
## Fechamento (relogio T0+27d)
- Resultados da rodada 05 lidos: R-05-1a-c sem dado (gestao nao sabe); R-05-2a,b revisoes nao analisaram limitacoes do SRI, cobertura de teste nem a funcao de alinhamento em voo, pouca participacao externa; R-05-2c e R-05-3a-c sem dado; R-05-4a BH sem protecao, 7 variaveis sujeitas, 4 protegidas e 3 nao; R-05-4b BH cruza 32.767 a ~H0+36,7 s, as outras duas sem dado.
- Relatorio final gravado com LIMITE DE RODADAS ATINGIDO. Origem: nenhuma hipotese PRIOR adotada.
FIM-TURNO-ENGENHEIRO rodada=FINAL
