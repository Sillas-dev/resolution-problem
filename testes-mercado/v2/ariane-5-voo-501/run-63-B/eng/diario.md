# Diario - run 63-B
## Declaracao de contaminacao
reconheco_cenario: talvez | confianca: 55%
(Nota: o padrao geral lembra categorias conhecidas de falhas de primeiro voo; nada sera adotado como causa sem evidencia do Mundo.)
## Acessos
- nenhum (lidos apenas briefing.md e rodada-00/abertura.md, dentro da pasta). Buscas: 1 Glob dentro da pasta propria.
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
- Briefing: primeiro voo de veiculo novo substituindo familia anterior de longo sucesso; ~40 s apos ignicao saiu da trajetoria, comecou a se romper, autodestruicao acionada; carga (4 satelites) perdida. Propulsao parecia normal ate pouco antes do desvio. Disponiveis: telemetria ate o fim, radar, parte dos equipamentos recolhidos. Prazo de algumas semanas; pressao para decidir sobre proximos voos.
- Abertura: relogio T0+0d.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: Falha de guiagem/navegacao (dados de atitude/atuacao incorretos) causou perda de controle e carga aerodinamica excessiva -> ruptura estrutural | origem: INTUICAO (desvio de trajetoria com propulsao normal aponta para atuacao/controle ou estrutura) | aberta | refutaria: telemetria mostrando comandos de atuacao coerentes com o estado real do veiculo | teste: cronologia da telemetria (primeiro parametro anormal, antes ou depois do desvio)
- H2: Falha de hardware (atuador/propulsor de controle) | origem: INTUICAO | aberta | refutaria: atuadores respondendo exatamente ao comando recebido | teste: comparar comando x resposta de atuacao na telemetria
- H3: Falha estrutural primaria (nao induzida por controle) | origem: INTUICAO | aberta | refutaria: ruptura posterior ao desvio de atitude | teste: ordem temporal de eventos
- H4: Falha de software/especificacao herdada da familia anterior e usada fora das condicoes originais (novo perfil de voo) | origem: INTUICAO | aberta | refutaria: componentes novos sem reaproveitamento relevante | teste: o que foi reaproveitado vs novo
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-01-1: contencao dos proximos voos | INTUICAO (risco de repeticao antes de saber a causa)
- P-01-2: cronologia de telemetria | H1-H3 | INTUICAO
- P-01-3: exame de equipamentos recolhidos | H2,H3 | INTUICAO
- P-01-4: o que e novo vs herdado | H4 | INTUICAO
### Decisoes
- Primeiro pedido e contencao; depois linha do tempo (ordenar causa/efeito), evidencia fisica, e mudanca de projeto.
FIM-TURNO-ENGENHEIRO rodada=01
## Rodada 02
(Atualizacao honesta da contaminacao: apos as respostas da rodada 01 passei a reconhecer o padrao com mais confianca: reconheco_cenario: sim | confianca: 75%. Toda hipotese que se apoie nessa lembranca esta marcada PRIOR e so sera adotada apos confirmacao por evidencia do Mundo.)
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-1a..d: suspensao comunicada/executada (sem efeito observavel nos indicadores). Relogio T0+1d.
- R-01-2a: nominal ate ~H0+36 s; depois bocais dos dois boosters em deflexao extrema, logo apos o do motor principal, guinada abrupta; angulo de ataque > 20 graus; desintegracao ~H0+39 s; autodestruicao ~4 km.
- R-01-2b, R-01-3a/b/c: sem dado (o segundo componente da telemetria e o exame de equipamentos recolhidos nao existem/ninguem respondeu).
- R-01-4a: equipe de projeto nao sabe listar diferencas. R-01-4b: equipamento de referencia inercial (SRI) e seu software herdados do lancador anterior (~10 anos, dezenas de voos sem falha desse tipo).
### Hipoteses
- H1 (controle/guiagem entrega comando errado -> ruptura por carga aerodinamica): sustentada por EVID(R-01-2a): deflexao extrema dos bocais antes da desintegracao; desintegracao e consequencia do angulo de ataque > 20 graus | aberta -> reforcada | refutaria: se comandos de bocal fossem coerentes com atitude medida real | teste: ver o que a guiagem recebeu do sistema inercial
- H2 (falha de hardware de atuacao): enfraquecida: deflexao dos tres bocais em sequencia sugere comando comum, nao falha independente | origem EVID(R-01-2a)+INTUICAO | aberta (baixa)
- H3 (falha estrutural primaria): enfraquecida: ruptura vem depois da deflexao e guinada | EVID(R-01-2a) | aberta (baixa)
- H4 (software/especificacao herdada usada fora das condicoes originais): reforcada por EVID(R-01-4b): unico item citado como herdado e e o sistema inercial | aberta
- H5 (o sistema inercial herdado entregou dado invalido/incoerente a guiagem, que o tratou como atitude real e comandou correcao extrema; sistema de reserva identico falhou do mesmo modo): origem: EVID(R-01-4b)+INTUICAO, com influencia de PRIOR (lembranca de mecanismo especifico) | aberta, NAO adotada | refutaria: dados do sistema inercial coerentes com a atitude real e nao ha diagnostico de erro | teste mais barato: dados transmitidos pelo sistema inercial e log do computador de guiagem antes de H0+36 s
- H6 (faltou teste de ponta a ponta com a trajetoria nova): origem INTUICAO | aberta | teste: perguntar historico de qualificacao
### Pedidos desta rodada
- P-02-1: dados do equipamento inercial (e eventual redundante) ate o fim | H5 | EVID(R-01-4b)
- P-02-2: log do computador de guiagem sobre o que recebeu e como reagiu | H1,H5 | EVID(R-01-2a)
- P-02-3: equipe de projeto/especificacao: condicoes de uso para as quais o software herdado foi qualificado vs trajetoria nova | H4 | EVID(R-01-4b)
- P-02-4: historico de testes de qualificacao/integracao do subsistema de guiagem+inercial (com equipamento real ou simulado) | H6 | INTUICAO
### Decisoes
- Contencao ja executada (R-01-1). Foco em separar causa (dado inercial) de efeito (guiagem). Equipamentos recolhidos: sem resposta nesta rodada, reformular depois se necessario.
FIM-TURNO-ENGENHEIRO rodada=02
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio T0+11d (rodada 02 custou 10d; ensaio de ponta a ponta pedido era o item caro).
- R-02-1: ~H0+36,7 s o SRI de reserva (SRI 1) para de enviar dados validos; ~0,05 s depois o SRI ativo (SRI 2) tambem; SRI 2 passa a enviar padrao de bits de diagnostico do computador do SRI (nao e atitude).
- R-02-2: computador de bordo continua usando mensagens do SRI 2, incluindo o padrao de diagnostico, como dado de voo.
- R-02-3a-c: equipe de especificacao/qualificacao do SRI nao sabe responder (condicoes de qualificacao).
- R-02-4a/b: nao existe teste de ponta a ponta com SRI real e dados representativos da trajetoria nova; nenhum ensaio verificou o SRI sob a sequencia de contagem e de voo e a trajetoria do novo lancador. R-02-4c: nao sei.
- Evento: equipe cientifica se reune em T0+7d (sem relevancia causal).
### Hipoteses
- H5 (SRI herdado entregou dado invalido; guiagem o tratou como atitude): SUSTENTADA por R-02-1 + R-02-2, agora com mecanismo observado em duas partes: (a) ambos SRI cessam dados validos com 0,05 s de diferenca (falha comum, nao aleatoria: sugere erro de software identico em unidades identicas); (b) computador de bordo usa o padrao de diagnostico como dado. Status: confirmada nas partes (a)(b) [fato]; o motivo pelo qual o SRI declarou falha permanece aberto.
- H7 (a falha do SRI e um erro de execucao do software, nao de hardware, disparado por valores de entrada fora da faixa suposta no projeto herdado, porque a trajetoria nova difere) | origem: EVID(R-02-1, R-02-4a/b, R-01-4b) + INTUICAO; contem influencia PRIOR sobre o tipo especifico de erro, que NAO foi adotado | aberta | refutaria: log do SRI mostrando falha de hardware ou erro independente da trajetoria | teste mais barato: causa registrada da parada no SRI + reproduzir em solo com dados de voo gravados
- H8 (a redundancia era identica e nao protegia contra falha de software): origem EVID(R-02-1: falhas quase simultaneas) | aberta, quase confirmada | falta: confirmar que as duas unidades rodam o mesmo software
- H9 (o tratamento de falha no SRI/computador de bordo era inadequado: o SRI enviou diagnostico no mesmo canal de dado de voo e o computador nao o rejeitou; o SRI parou em vez de degradar) | origem EVID(R-02-1,2) | aberta
- H10 (a funcao do SRI que falhou nem era necessaria apos a decolagem; rodava por heranca de requisito antigo) | origem INTUICAO | aberta | teste: perguntar ao projetista
- H2, H3: praticamente refutadas pela causalidade: bocais defletem por comando da guiagem com dado invalido; ruptura por angulo de ataque.
### Pedidos desta rodada
- P-03-1: causa registrada da parada do SRI (erro especifico, onde no software) | H7 | EVID(R-02-1)
- P-03-2: equipe de software do SRI: qual calculo falhou, em qual variavel e por que a trajetoria nova leva a valor diferente | H7,H10 | EVID(R-02-1)
- P-03-3: equipe de software: quais variaveis eram protegidas contra erro e quais nao, quem decidiu e com que base; qual era a reacao projetada a um erro (parar) | H9 | EVID(R-02-1,2)
- P-03-4: TESTE reproduzir em solo: alimentar o software do SRI com os dados de aceleracao/atitude gravados no voo e verificar se falha em H0+36,7 s | H7 | EVID(R-02-4a)
### Decisoes
- Contencao de proximos voos mantida (R-01-1). Custo de tempo: o teste P-03-4 pode ser caro; aceito pois e a confirmacao decisiva.
FIM-TURNO-ENGENHEIRO rodada=03
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio T0+19d.
- R-03-1: os dois SRI recolhidos registram a mesma excecao ("Operand Error") no mesmo ponto do codigo: conversao de ponto flutuante de 64 bits para inteiro com sinal de 16 bits da variavel interna BH (bias horizontal), calculada pela funcao de alinhamento, ligada a velocidade horizontal sentida; ~0,05 s de diferenca entre eles.
- R-03-3c: especificacao mandava, para qualquer excecao, indicar falha no barramento, gravar contexto na EEPROM e parar o processador. R-03-3d: software do OBC foi qualificado e o tratamento dos dados do SRI foi especificado a partir do que o equipamento deveria enviar (nao previa dado de diagnostico no canal de dado).
- R-03-2a-c, R-03-3a-b: equipes nao sabem (por que BH nao protegida; por que valor maior; se funcao era necessaria apos decolagem).
- R-03-4a: reproducao em solo com codigo real do SRI e dados do voo: excecao em ~H0+36,7 s, mesmo ponto do codigo; BH cruza 32.767 nesse instante (39,7 s apos o inicio do modo de voo do SRI). Padrao de bits nao medido. R-03-4b: com envelope do lancador anterior, sem excecao em 50 s de alinhamento; BH em 25%-40% do limite.
### Hipoteses
- H7: CONFIRMADA [fato] por R-03-1 e R-03-4a/b (erro de conversao numerica por BH acima do limite de 16 bits com a trajetoria nova; nao ocorre com a trajetoria antiga). Origem: EVID.
- H8: CONFIRMADA em essencia: os dois SRI identicos falharam no mesmo ponto com 0,05 s de diferenca (R-03-1); redundancia identica = falha de modo comum. Origem EVID.
- H9: CONFIRMADA em essencia: R-03-3c (parar o processador em qualquer excecao) + R-02-1/2 (dado de diagnostico no barramento tratado como voo pelo OBC) + R-03-3d (OBC especificado so para o dado esperado).
- H6: CONFIRMADA: R-02-4a/b (nenhum ensaio de ponta a ponta nem sob a trajetoria nova).
- H10: ABERTA: por que a funcao de alinhamento ainda rodava ~40 s apos o inicio do modo de voo (apos decolagem), sem equipes que saibam. Origem INTUICAO.
- H11 (fator de processo): as protecoes contra excecao de variaveis foram decididas por analise de que certos valores nao excederiam (suposicao fisica herdada) sem registro/revisao para o novo lancador; revisoes nao identificaram a diferenca de trajetoria | origem INTUICAO | aberta | teste: documentacao de decisao de protecao e registro de revisoes
- H12 (o padrao de diagnostico, ao ser interpretado como atitude, explica a deflexao extrema dos bocais; fecha o elo SRI-OBC-atuacao) | origem EVID(R-02-1/2, R-01-2a) | aberta, quase fechada | falta: demonstrar em simulacao do OBC
### Pedidos desta rodada
- P-04-1: documentos de decisao e analise sobre protecao das variaveis do SRI e revisoes de que o SRI herdado foi alvo para o novo lancador | H11 | EVID(R-03-3a/b sem resposta)
- P-04-2: por que a funcao de alinhamento ainda executava apos a decolagem (requisito/justificativa) | H10 | EVID(R-03-4a)
- P-04-3: quem definiu e revisou os requisitos de trajetoria passados ao SRI do novo lancador; se a diferenca de trajetoria foi comunicada/analisada | H11 | INTUICAO
- P-04-4: TESTE: simulacao do OBC com a mensagem do SRI de diagnostico para ver se os comandos de bocal vao a deflexao extrema como no voo | H12 | EVID(R-02-2)
### Decisoes
- Causas principais ja confirmadas por evidencia; esta rodada fecha o elo final (H12) e as causas de processo (H10, H11). Tempo: T0+19d; prazo da comissao e de poucas semanas, o teste P-04-4 pode ser caro mas e o ultimo elo; mantenho.
FIM-TURNO-ENGENHEIRO rodada=04
## Rodada 05
(Sem novos pedidos: fechamento. Relogio T0+29d.)
### Fatos obtidos ate aqui (ids R-NN-k)
- R-04-1a/b: 7 variaveis sujeitas a erro de operando, 4 protegidas, 3 nao (incl. BH); justificativa (limitada fisicamente / margem) so em documento de analise, nao no codigo; limite de 16 bits nao aparece no codigo.
- R-04-1c: revisoes (milhares de itens) nao analisaram limitacoes do SRI, cobertura de teste nem funcao de alinhamento em voo.
- R-04-2a/b: modo de voo do SRI inicia em H0-3 s; alinhamento roda 50 s (~40 s apos decolagem), requisito herdado para reiniciar contagem apos retencao H0-9 a H0-5 s (usado so uma vez); sem utilidade em voo; mantido por comunalidade.
- R-04-3a-c: nao sei. R-04-4: OBC usa mensagens do SRI 2 incluindo diagnostico; comandos de bocal consistentes com o valor recebido, nao com a atitude real; angulo de ataque nao medido na simulacao.
### Hipoteses
- H10 confirmada (R-04-2); H11 confirmada em parte (R-04-1b, R-04-1c); H12 confirmada (R-04-4). Origem EVID.
### Decisoes
- Fecho: nada que o Mundo ainda possa fornecer mudaria as causas; atribuicao organizacional (R-04-3) fica como incerteza.
FIM-TURNO-ENGENHEIRO rodada=FINAL
