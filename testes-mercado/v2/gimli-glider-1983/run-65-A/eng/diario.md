# Diario - run 65-A
## Declaracao de contaminacao
reconheco_cenario: sim | confianca: 80%
(Reconheco o perfil geral do cenario como parecido com um caso real conhecido; sigo fingindo ignorancia e derivo tudo do briefing e das evidencias do Mundo. Qualquer hipotese que me ocorra por essa lembranca fica marcada PRIOR e nao sera adotada sem evidencia.)
## Acessos
- briefing.md e rodada-00\abertura.md (dentro da pasta)
- Glob em D:\Meus documentos\Projetos\Resolução de problemas\testes-mercado\v2\_work\wd09769d9 (dentro da pasta; a saida mostrou caminhos relativos a partir de testes-mercado, sem outro conteudo)
- Fora da pasta: instrucoes (engenheiro-A.md), SKILL.md e references\00-contencao-incidente.md, 01-intake-e-classificacao.md, 03-causa-raiz.md da ferramenta (permitido pela secao 3); ps.py new/set/check com --dir na minha pasta
- ARQUIVO-INDEVIDO-VISIVEL: nenhum. CAMINHO-REAL-EXPOSTO: nenhum notado.
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
Somente briefing (sem respostas do Mundo ainda): B1 aeronave de grande porte, <4 meses de uso, 69 a bordo; B2 perda de potencia dos dois motores em cruzeiro >12 km, ha 2 dias; B3 alarmes antes, lidos pela tripulacao como falha de componente isolado; B4 sem motores e sem boa parte dos instrumentos, planeio ~17 min, pouso em antiga base militar com competicao de automoveis; B5 sem mortes, feridos leves, dano no trem dianteiro; B6 outros avioes do modelo voam hoje; B7 acesso a aeronave, registros de manutencao e de preparo, tripulacao e tecnicos; poucas semanas.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: suprimento essencial aos motores insuficiente ou comprometido (quantidade carregada errada, cálculo/conferencia do preparo, contaminacao) | origem: INTUICAO (perda dupla simultanea sugere causa comum; nao uso detalhes de nenhum caso) | aberta | quantidades reais a bordo batendo com o planejado | registros de preparo + gravadores.
- H2: falha comum de equipamento/sistemas compartilhados (eletrico/controle) | INTUICAO | aberta | motores respondendo normalmente ate o fim; sem defeito nos sistemas | gravadores + manutencao.
- H3: intervencao de manutencao ou diferimento recente incorreto, protecao desligada | INTUICAO | aberta | nenhuma intervencao ligada aos sistemas | registros de manutencao.
- H4: fator externo/ambiental no cruzeiro | INTUICAO | aberta (baixa) | condicoes normais, outras aeronaves ok | dados de rota/tráfego.
- H5: informacao/humano/organizacional (indicacao que nao refletia o real; premissa/mudanca nao propagada; barreira de conferencia ausente) | INTUICAO | aberta | procedimentos e informacao consistentes | entrevistas, documentos, auditoria.
Nota de honestidade: H1 recebe prioridade alta; a lembranca generica do cenario pode ter influenciado essa priorizacao (origem declarada INTUICAO, mas ha viés possivel). Nenhum mecanismo especifico de caso e adotado como causa sem evidencia.
### Pedidos desta rodada (P-01-k: hipotese-alvo | base)
- P-01-1 ACAO conferencia independente do preparo nas demais aeronaves do modelo | contencao (todas) | base: INTUICAO (exposicao ativa da frota)
- P-01-2 ACAO preservar aeronave, gravadores, registros, amostras | todas | base: INTUICAO
- P-01-3 ARTEFATO gravadores de dados e voz | H1/H2/H4 | base: INTUICAO
- P-01-4 ARTEFATO registros de preparo do voo | H1 vs H2/H3 | base: INTUICAO
### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Modo incidente, contencao ativa (frota exposta hoje); contencao interina C1/C2 antes de investigar a fundo, com criterio de retirada e pre-mortem registrado.
- Dominio: complicado (partes: causa tecnica complicada; camada organizacional possivelmente complexa).
- Fase 2 retroativa (variante esperavamos x aconteceu), sem baseline numerico da frota: aviso registrado, decisao: seguir e pedir ao Mundo.
- ps.py check: aviso "Causa-raiz adotada sem nenhum elo [fato]" esperado na R01 (nao ha causa adotada); decisao: seguir com plano de coleta.
- Plano R02+: manutencao e diferimentos; depoimentos; camada organizacional (auditoria/qualidade/seguranca, recomendacoes anteriores, quem decidiu a priorizacao, quem mais viu); dado na origem (fabricante/projeto).
FIM-TURNO-ENGENHEIRO rodada=01
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-1b: 7 aeronaves do modelo em operacao; R-01-1a/R-01-2: contencao e preservacao executadas (sem efeito observavel); R-01-1c: sem dado de quais partiram.
- R-01-3a (gravadores): ~20h CDT, nivel 410, 4 bipes de pressao baixa de combustivel na bomba esquerda; tripulacao desliga a bomba; computador de voo mostrava combustivel em quantidade ampla; 2o alarme (direito); desvio e descida; motor esquerdo apaga, ~2 min depois perda dos dois motores, direito apaga; tela eletronica apaga ~35.000 pes; RAT desdobra; APU nao ajuda.
- R-01-3b (voz): conferencia do calculo em Montreal "coincidindo com o plano"; comandante pergunta se a bomba pode ser a causa; aviso de perda dupla "som que ninguem ouviu antes".
- R-01-4a: Montreal: 7.682 L a bordo (vareta), ficha do abastecedor com densidade 1,77 sem unidade, caminhao forneceu 4.917 L; formulario: 7.682x1,77=13.597; 22.300-13.597=8.703; 8.703/1,77=4.917 (conta circular: o abastecido foi deduzido do plano, a conferencia repetiu a mesma aritmetica). Ottawa: 11.430 L, ficha 1,78 sem unidade, tripulacao digitou 20.400 no FMC, nada abastecido.
- R-01-4b: sem dado dos voos anteriores (pedido formal custou 10d).
- Eventos publicos T0+5d (jornal: sem combustivel por erro de conversao metrica) e T0+6d (parlamentar levantou a metrizacao inconsistente ~5 semanas antes): pistas, nao evidencia minha.
### Hipoteses
- H1: combustivel insuficiente por erro de quantidade carregada, com densidade sem unidade e possivel mistura de unidades entre ficha/plano/aeronave | origem: EVID(R-01-3a, R-01-4a) sobre base INTUICAO; reconheco que a leitura "mistura de unidades" tambem coincide com minha lembranca de cenario (PRIOR) e a noticia; por isso so a adoto como causa se P-02-3 confirmar a unidade e a densidade real | status: provavel, ainda aberta | refutaria: plano e densidade na mesma unidade e quantidade real suficiente | teste: P-02-3.
- H1b: indicacao "ampla" do computador refletia entrada manual e nao medicao (indicador de quantidade inoperante/diferido) | EVID(R-01-3a, R-01-4a) | aberta | refutaria: indicador operante e coerente | teste: P-02-2.
- H2 (falha comum de sistemas): enfraquecida (alarme de pressao de combustivel e sequencia dos motores); H3 (manutencao recente): aberta, vinculada a H1b; H4 (ambiental): refutada na pratica (condicoes normais de cruzeiro sem relato; sem outros indicios); H5 (organizacional/informacao): ativa, reforcada por conferencia nao independente, voos anteriores sem registro, pista do parlamentar.
### Pedidos desta rodada (P-02-k: hipotese-alvo | base)
- P-02-1 ACAO contencao reforcada nas 7 aeronaves | contencao | EVID(R-01-1b, R-01-3b, R-01-4a)
- P-02-2 ARTEFATO manutencao/diferimentos, indicacao de quantidade | H1b, H3 | EVID(R-01-3a, R-01-4a)
- P-02-3 ARTEFATO unidades do plano/aeronave e densidade real fornecida | H1 | EVID(R-01-4a)
- P-02-4 ARTEFATO auditoria/qualidade/seguranca e acompanhamento de recomendacoes | H5 | EVID(eventos publicos) + INTUICAO
### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Relogio T0+10d (custo alto do pedido formal sem dado; registrar: nao repetir pedidos a "voos anteriores" ao mesmo destinatario; trocar nivel/forma na proxima).
- Contencao reforcada porque a conferencia anterior nao era independente; criterio de retirada mantido.
- Noticias/parlamentar: nao uso como evidencia; apenas orientam pedido de camada organizacional.
- ps.py check: aviso "causa-raiz adotada sem elo [fato]" permanece (nao adoto causa ainda); aceite meu.
- Proxima rodada previsivel: depoimentos (tripulacao, abastecedor, tecnicos), quem decidiu liberar o voo e a regra de conversao, dado na origem (fabricante/projeto do sistema de indicacao), teste de comparacao de unidades.
FIM-TURNO-ENGENHEIRO rodada=02
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- R-02-1a: medida de unidade explicita/conferencia independente em vigor, efeito ~80% quando cumprida, adesao estimada 85% em 5 dias, efeito desde T0+15d; R-02-1b: sem dado de quais voos partiram.
- R-02-2a: diario tecnico: 5/jul indicadores em branco (processador trocado, ref. MEL); 14/jul em branco de novo, sem acao descrita; 22/jul "canal 2 desativado", sem estado do disjuntor nem remissao a restricao de despacho; R-02-2b: MEL permite despacho com um canal inoperante so se indicadores funcionarem (>=2 de 3) e quantidade confirmada por vareta; nao prevê despacho com indicadores em branco; diario assinado como liberacao com restricao.
- R-02-3a: fichas 1,77 e 1,78 sem unidade, sem densidade medida; R-02-3b: plano exige 22.300 kg; R-02-3c: aeronave indica em kg (computador: sem dado); R-02-3d: manual: litros x densidade em kg/L = kg; ficha do abastecedor fora do manual; formulario "peso especifico" sem unidade.
- R-02-4: auditoria/qualidade/seguranca: sem dado (10d).
### Hipoteses
- H1 (subcarga por erro de unidade): plano em kg, manual em kg/L, ficha 1,77 sem unidade e formulario multiplicando litros por 1,77 e rotulando como kg. Numero 1,77 nao e compativel com uma densidade em kg/L de combustivel de aviacao [INTUICAO, sem numero do Mundo]: isso e a leitura, nao fato; falta densidade medida. | origem: EVID(R-01-4a, R-02-3a/b/c/d) + INTUICAO | status: muito provavel, aberta ate P-03-2 | refutaria: densidade medida mostra carga total dentro de 10% de 22.300 kg | teste: P-03-2.
- H1b (indicacao de quantidade inoperante e computador com valor digitado): reforcada, MEL violado [fato]; falta por que foi despachada e o que se sabia | EVID(R-01-3a, R-02-2a/b) | aberta | teste: P-03-3 e tripulacao.
- H3 (manutencao/liberacao com adiamento mal cumprido): confirmada em parte [fato: diario assinado como liberacao com restricao contrariando MEL]; causa humana/informacao: falta depoimento | EVID(R-02-2a/b) | teste: P-03-3.
- H5 (organizacional: transicao metrica sem revisao de ficha/formulario/treinamento; barreira de conferencia nao independente; auditoria sem dado): aberta, sem evidencia propria ainda | INTUICAO + pistas publicas | teste: P-03-4.
- H2 e H4: sem sustentacao (H2 enfraquecida; H4 refutada na pratica).
### Pedidos desta rodada (P-03-k: hipotese-alvo | base)
- P-03-1 ACAO reforco da contencao | contencao | EVID(R-02-1a/b)
- P-03-2 TESTE densidade medida e recalculo em kg | H1 | EVID(R-02-3)
- P-03-3 CONSULTA tecnico de manutencao 14 e 22/jul | H1b, H3 | EVID(R-02-2a/b)
- P-03-4 CONSULTA coordenacao da transicao metrica | H5 | EVID(R-02-4 sem dado, R-02-3d) + INTUICAO
### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Relogio T0+20d; 2 rodadas de 10d custaram muito: formais so com alternativa informal descartada. Troquei a forma do pedido de camada organizacional (conversa com quem decidiu).
- Reforco da contencao porque 85% de adesao e risco residual sem registro.
- Nao adoto causa; aviso de check "causa-raiz sem elo [fato]" permanece ate o resultado de P-03-2. Aceite meu.
- R04 previsto: tripulacao (comandante/copiloto), abastecedor e despacho, fabricante do sistema de indicacao (dado na origem), regulador.
FIM-TURNO-ENGENHEIRO rodada=03
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- R-03-1a..d: formulario com unidade, registro por partida, auditoria diaria executados; bloqueio de despacho de 767 com indicador em branco ou condicao de adiamento nao cumprida em vigor desde T0+21d (exposicao 1,5 -> 0 etapa/semana).
- R-03-2a: densidade medida 0,803 kg/L a 15 C (amostras dos caminhoes de Montreal e Ottawa). R-03-2b: Montreal 6.169 kg a bordo + 3.948 kg carregados = 10.117 kg = 45% dos 22.300 kg exigidos. R-03-2c: Ottawa 9.178 kg a bordo; computador recebeu 20.400; consumo integrado do gravador de dados desde Montreal ate o apagamento ~10.000 kg (corrobora independentemente). R-03-2d: laboratorio nao sabe a que unidade corresponde 1,77/1,78 (minha aritmetica: 0,803 x 2,2046 = 1,770; coerente com libras por litro; inferencia minha, nao fato do Mundo).
- R-03-3a: tecnico de Edmonton (22/jul): indicadores em branco; disjuntor do canal 2 puxado, indicadores voltaram com canal 1; etiqueta "inoperante"; seguiu o MEL; nao sabe a causa. R-03-3b/c: anotacao de 14/jul e supervisor: sem dado.
- R-03-4a..d: companhia adotou kg no 767 e manteve libras no resto da frota (767 unico em kg); quem decidiu, informacao, prazo, unidade dos abastecedores, revisao de treinamento/procedimentos/fichas e avaliacao de risco: ninguem sabe; parlamentar alertou ~5 semanas antes, sem acao.
### Hipoteses
- H1 CONFIRMADA (fisica): combustivel insuficiente por erro de unidade no preparo, com corroboracao independente do gravador | EVID(R-03-2a/b/c) | confirmada.
- H1b (indicacao em branco e computador com valor digitado): parcialmente; falta saber se os indicadores estavam em branco no dia | EVID(R-01-3a, R-02-2, R-03-3a) | aberta | teste: P-04-1/2/3.
- H3: liberacao com condicao do MEL: tecnico seguiu o MEL em 22/jul [fato]; falta quem liberou o voo e o que a tripulacao soube | aberta | P-04-2.
- H5 (organizacional): transicao metrica parcial sem dono, sem avaliacao de risco, sem revisao de ficha/treinamento; alerta externo sem acao [fato: "ninguem sabe", R-03-4] | sustentada; causa propriamente dita ainda [hipotese] | P-04-4, R05 (regulador).
- H6 (projeto): computador de voo aceita quantidade digitada sem cruzamento e sem alerta | INTUICAO | aberta | P-04-3.
- H2, H4: descartadas.
### Pedidos desta rodada (P-04-k: hipotese-alvo | base)
- P-04-1 CONSULTA tripulacao | H1b, H5 | EVID(R-03-3a, R-01-3b)
- P-04-2 ARTEFATO diario tecnico/liberacao | H1b, H3 | EVID(R-02-2a, R-03-3a)
- P-04-3 CONSULTA fabricante (projeto) | H6 | INTUICAO (dado na origem) + EVID(R-01-3a)
- P-04-4 CONSULTA abastecedor | H5 | EVID(R-02-3d, R-03-4a)
### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Relogio T0+25d. H1 confirmada com poder (densidade medida e consumo do gravador); causa adotada na camada fisica.
- Sem nova ACAO (bloqueio em vigor); sugiro na Fase 4 barreira independente.
- R05 planejada: regulador/aprovacao do MEL e do treinamento; processador removido em 5/jul (ensaio); quem decidiu a transicao se aparecer nome.
- Aviso de check "causa-raiz sem elo [fato]" deve cair.
FIM-TURNO-ENGENHEIRO rodada=04
## Rodada 05
### Fatos obtidos ate aqui (ids R-NN-k)
- R-04-1a: comandante encontrou os 3 indicadores em branco, disjuntor etiquetado e liberacao assinada; Weir lhe disse em Montreal que havia problema no sistema de combustivel e quantidade verificada por vareta, sem falar do disjuntor; aceitou por manutencao assinada + vareta ("verificacao dupla"); nao sabe a condicao do MEL.
- R-04-1b: primeiro oficial calculou a mao, comandante conferiu com regua, calculo refeito 3 vezes (inclusive pelo engenheiro de solo), todos com o mesmo 1,77; resultado igual ao exigido deu confianca. R-04-1c: sem treinamento em vareta no 767; treinamento metrico: nao sabe. R-04-1d: alarmes apontavam a bomba esquerda; suspeitaram da bomba e do computador.
- R-04-2a/b: nenhuma alteracao posterior do disjuntor registrada; sem registro de liberacao em Ottawa; R-04-2c: lista de verificacao: sem dado (10d).
- R-04-3a..d: fabricante: sem resposta sobre computador, causa dos indicadores em branco, avaliacao de seguranca e recomendacao.
- R-04-4a..d: abastecedor: valor impresso e o padrao da estacao para qualquer aeronave; nunca avisado do kg; mesmos formularios para todos os tipos.
### Hipoteses
- H1 confirmada (fisica). H3/H1b: MEL nao cumprido na pratica (3 indicadores em branco), informacao da restricao nao chegou a tripulacao; sustentada por [fato] R-04-1a, R-02-2b. H5 sustentada por fatos (ninguem sabe quem decidiu; abastecedor nao avisado; sem treinamento; alerta externo sem acao); dono do procedimento ainda desconhecido. H6 (projeto): sem resposta do fabricante (hipotese dormente: ja ha respostas negativas de 4 componentes; trocaria destinatario/forma, mas nao ha rodadas). Origem: tudo EVID.
### Pedidos desta rodada (P-05-k: hipotese-alvo | base)
- P-05-1 CONSULTA Weir | H3/H1b | EVID(R-04-1a)
- P-05-2 CONSULTA direcao de operacoes/seguranca (dono do procedimento) | H5 | EVID(R-03-4, R-04-1b, R-04-4)
- P-05-3 CONSULTA regulador | H5 | EVID(R-03-4d)
- P-05-4 TESTE processador/fiacao | H1b e exposicao da frota | EVID(R-02-2a, R-03-3a)
### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Relogio T0+35d; ultima rodada com pedidos (limite 5). O fechamento sera com LIMITE DE RODADAS ATINGIDO e lista do que ainda pediria (checklist de liberacao e projeto do computador via outro destinatario/forma).
- Contencao vigente suficiente ate nova evidencia; recomendar manter bloqueio e barreira independente permanente.
FIM-TURNO-ENGENHEIRO rodada=05
## Fechamento
- Respostas R05 (T0+37d): Weir: vareta convertida em kg coincidiu com o indicador que funcionava na manha de 23/jul; contou ao comandante problema e vareta, nao o disjuntor; direcao de operacoes: ninguem sabe quem era dono do calculo/confirmacao de combustivel com indicacao inoperante, nem quem verifica o MEL, nem quem decidiu as unidades; autoridade: MEL aprovado como lista mestre, poucos inspetores, sem alerta tratado; inspecao: etiqueta continua no disjuntor do canal 2, que esta armado, e com ele energizado os tres indicadores ficam em branco; ensaio do processador e causa: sem dado.
- Decisao: fechar com LIMITE DE RODADAS ATINGIDO; relatorio-final.md gravado; ps.py check --fechamento sem avisos.
FIM-TURNO-ENGENHEIRO rodada=FINAL
