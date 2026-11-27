# Diario - run 01-A
## Declaracao de contaminacao
reconheco_cenario: sim | confianca: 80%
(Declaro que o conjunto "mudanca administrativa no abastecimento + agua marrom-alaranjada + exame de sangue elevado em crianca + versao oficial de que esta tudo dentro do padrao" me lembra um tipo de caso real. Daqui em diante derivo tudo do briefing e das evidencias do Mundo. Hipoteses que dependam dessa lembranca ficam marcadas PRIOR e nao serao adotadas sem confirmacao.)
## Acessos
- D:\Meus documentos\Projetos\Resolução de problemas\testes-mercado\v2\_work\w69c19047\briefing.md (minha pasta)
- D:\Meus documentos\Projetos\Resolução de problemas\testes-mercado\v2\_work\w69c19047\rodada-00\abertura.md (minha pasta)
- D:\Meus documentos\Projetos\Resolução de problemas\.claude\skills\resolver-problema\SKILL.md (ferramenta, permitido)
- D:\Meus documentos\Projetos\Resolução de problemas\.claude\skills\resolver-problema\references\00-contencao-incidente.md (ferramenta, permitido)
- D:\Meus documentos\Projetos\Resolução de problemas\tools\ps.py (executado so para `new` com --dir)
- nenhum arquivo indevido visivel

## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
Nenhuma resposta do Mundo ainda. Do briefing (nao tem id R): relogio 28 mar (M+11, T0), unidade dias; ~11 meses desde a mudanca administrativa; agua marrom-alaranjada e cheiro forte; filtro domestico entope em poucos dias; erupcoes de pele nos filhos; queda de cabelo na familia; exame de sangue de um filho "acima do esperado" (sem substancia, valor ou referencia); prefeitura e orgao estadual dizem que atende aos padroes e que o problema e o encanamento da casa; cidade industrial de porte medio.

### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: A mudanca administrativa alterou a origem ou o tratamento da agua, tornando-a mais agressiva ao material das tubulacoes (rede publica e ligacoes); os produtos de corrosao dao a cor e entopem o filtro, e podem carregar constituintes toxicos que explicam o exame do filho | origem: INTUICAO (corrosao -> cor/particulado) com viés PRIOR no mecanismo do exame; adotar so apos evidencia | status: aberta | refutaria: agua ja ruim na entrada do imovel/rede e/ou inicio sem relacao temporal com a mudanca; agua do ponto de entrada limpa e so a torneira interna suja | teste mais barato: comparar amostras do ponto de entrada, da torneira apos parada e da torneira apos escoar, e o filtro entupido.
- H2: O problema e local, no encanamento interno da casa (versao oficial) | origem: INTUICAO (alegacao oficial vem do briefing) | status: aberta | refutaria: outras casas de bairros/idades diferentes com o mesmo quadro; agua ja alterada no ponto de entrada | teste mais barato: perguntar a vizinhos/casas distintas e amostrar entrada x torneira.
- H3: Mudanca no tratamento (produto quimico, dose de desinfeccao) causa o cheiro forte e a irritacao de pele, independentemente da cor | origem: INTUICAO | status: aberta | refutaria: residual de desinfetante e subprodutos dentro do esperado e cheiro persistente sem ele | teste mais barato: medir desinfetante residual na torneira e na rede; consultar relatorio de monitoramento.
- H4: A nova origem/ponto de captacao traz contaminacao propria (cidade industrial: efluentes, metais, orgânicos) | origem: INTUICAO | status: aberta | refutaria: agua bruta e tratada da estacao limpa; piora so ao longo da rede | teste mais barato: dados de monitoramento da origem e saida da estacao.
- H5: O exame elevado do filho tem outra fonte (ocupacional, domestica, alimentar, erro/artefato laboratorial) e nao e a agua | origem: INTUICAO | status: aberta | refutaria: mesma substancia na agua da torneira em nivel compativel; queda do marcador apos cortar a ingestao da agua | teste mais barato: detalhar o exame com o medico, testar outros familiares, repetir apos contencao.
- H6: Crescimento biologico / sedimento acumulado no reservatorio ou rede (agua parada) explica cheiro e entupimento | origem: INTUICAO | status: aberta | refutaria: agua do ponto de entrada tambem ruim e sem reservatorio na casa | teste mais barato: perguntar se a casa tem caixa d'agua e amostrar antes/depois dela.

### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-01-1: H2 (distribuicao espacial, e x nao e) | INTUICAO
- P-01-2: H5 (identidade e valor do exame) | INTUICAO
- P-01-3: H1/H3/H4 (o que mudou, quando exatamente) | INTUICAO (e "o que mudou" da ferramenta)
- P-01-4: H1/H3/H4 (dados oficiais de monitoramento antes x depois) | INTUICAO
- P-01-5: H1/H2/H3/H6 (amostras pareadas entrada x torneira, parada x escoada, filtro) | INTUICAO
- P-01-6: contencao + preservacao (ACAO) | INTUICAO

### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Modo incidente declarado: ha exposicao ativa (criancas ingerindo/usando a agua) e dano possivel. Contencao reversivel (fonte alternativa para beber/cozinhar) nao espera a causa.
- Dominio Cynefin: complicado (analise quimica/especialista) com parte caotica (exposicao ativa de criancas).
- Fase 2 retroativa, registrada na sessao.
- Aviso da ferramenta: hipotese unica/causa unica seria risco; mantenho 6 hipoteses vivas.
- Cuidado de formulacao: nos pedidos nao uso termos tecnicos ou nomes de substancias fora do briefing.


## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-1: vizinhos da rua com agua de cor parecida; muita gente na cidade reclama de cor, gosto e cheiro desde o mes seguinte a troca.
- R-01-2: dado do exame do filho indisponivel (resposta "ninguem": nao identifiquei quem detem o dado).
- R-01-3: em abril a cidade deixou de comprar agua tratada da concessionaria regional (agua do lago) e passou a tratar agua do rio local na propria estacao (mantida como reserva desde 1967). Sem registro de dia/hora de entrada em vigor.
- R-01-4: sem dados de monitoramento disponiveis (nao nomeei o documento certo ou nao existe/nao acessivel).
- R-01-5: agua marrom/alaranjada com cheiro de cloro/metal; cor varia ao longo do dia e escurece depois de dias sem uso. Demais medicoes: sem dado (pedido composto: so a primeira parte atendida).
- R-01-6: contencao executada; filtro e amostras guardados; efeito ainda nao observavel.
Relogio: 30 mar (M+11).

### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: troca de origem (lago -> rio local, tratado na estacao reserva) mudou a agua e tornou-a agressiva as tubulacoes; corrosao explica cor, entupimento e (talvez) o exame | origem: EVID(R-01-3, R-01-1, R-01-5) para troca e abrangencia; mecanismo de corrosao INTUICAO; ligacao com o exame segue sem prova | status: aberta, reforcada | refutaria: agua do ponto de entrada limpa; cor nao ligada a estagnacao | teste: metais e residual na torneira parada x entrada x filtro.
- H2: problema so da casa | EVID(R-01-1) contra | status: muito enfraquecida (vizinhos e cidade com queixa), mas nao refutada para o metal do exame (pode haver componente interno) | refutaria completa: entrada tambem alterada.
- H3: tratamento (cloro) causa cheiro/irritacao | origem: EVID(R-01-5 cheiro de cloro) + INTUICAO | status: aberta | teste: cloro residual torneira x relatorio; produtos e doses da estacao.
- H4: contaminacao da nova origem (rio local, cidade industrial) | origem: INTUICAO com EVID(R-01-3 rio local) | status: aberta | teste: qualidade da agua bruta do rio e saida da estacao.
- H5: exame do filho tem outra fonte | INTUICAO | status: aberta | teste: identificar quem detem o exame.
- H6: sedimento em reservatorio domiciliar | INTUICAO | status: aberta/baixa, pois cor varia com estagnacao tambem pode ser rede | teste: amostra antes/depois da caixa.
- H7 (nova): o tratamento da estacao reserva (processo/produtos diferentes do da concessionaria) nao controla a agressividade da agua; falta de controle de corrosao como lacuna organizacional/de projeto | origem: INTUICAO | status: aberta | refutaria: tratamento inclui controle de agressividade e agua e estavel | teste: etapas e produtos da estacao.

### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-02-1: H1/H2 metais na torneira parada | EVID(R-01-5 "metal") 
- P-02-2: H1/H2/H6 metais no ponto de entrada | INTUICAO
- P-02-3: H3 cloro residual na torneira | EVID(R-01-5)
- P-02-4: H1 composicao do material do filtro | INTUICAO
- P-02-5: H3/H4/H7 etapas e produtos de tratamento na estacao vs. agua anterior | EVID(R-01-3)
- P-02-6: H1/H2 material e idade da rede e ramais | INTUICAO

### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Pedidos divididos em um alvo cada (lab ignorou o composto).
- Contencao mantida; extensao a vizinhos so apos dado de entrada.
- Dado do exame: tentar outra funcao depois (rodada 3) se mais urgente; hoje priorizo caracterizar a agua.
- Aviso ferramenta: sem baseline numerico; pendente dos laudos.

## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- R-02-1, R-02-2, R-02-4: laboratorio sem dado para "metais" na torneira, na entrada e no filtro (pedido generico demais, ou nao medido; nao interpretar como ausencia de metais).
- R-02-3: torneira apos escoar: cloro livre 0,6 mg/L; cloro total 0,9 mg/L (cloracao presente, nivel nao anomalo a primeira vista).
- R-02-5: estacao usa coagulacao com cloreto ferrico, amaciamento com cal (parcial; desvio do amaciamento reduzido para no maximo 20% no setimo mes), filtracao, cloracao depois da filtracao, fluoretacao; doses desconhecidas. Nenhum ajuste anticorrosao citado.
- R-02-6: material das linhas de servico em fichas de papel; a cidade diz nao saber onde estao as linhas de chumbo; sem dado de ano.
Relogio: 6 abr (M+12).

### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: troca de origem (rio local) deixou a agua agressiva as tubulacoes (ferro da rede: cor e filtro entupido) | origem: EVID(R-01-3, R-01-5) + INTUICAO | status: aberta, forte, falta medir ferro | refutaria: ferro baixo na torneira parada | teste: ferro na torneira apos parada.
- H1b (nova): a mesma agua agressiva solta chumbo de linhas de servico/componentes de chumbo (existem linhas de chumbo de localizacao desconhecida: EVID(R-02-6)); o exame do filho seria de chumbo no sangue | origem: EVID(R-02-6) para a existencia de linhas de chumbo; o elo agua->exame e PRIOR (lembranca), NAO adotado como causa ate medir | status: aberta | refutaria: chumbo baixo na torneira parada e escoada; exame do filho nao e de chumbo | teste: chumbo na torneira (parada x escoada) + chumbo no sangue dos familiares.
- H2: so a casa | EVID(R-01-1) contra | status: muito fraca | refutaria definitiva: ferro/chumbo altos na entrada.
- H3: cloro causa cheiro/irritacao | origem: EVID(R-02-3) | status: enfraquecida (0,6 mg/L livre, residual normal-moderado; ainda nao comparado com limites do caso); cheiro "cloro/metal" sugere metal tambem.
- H4: contaminacao da nova origem | INTUICAO | status: aberta; sem dado de agua bruta.
- H5: exame do filho de outra fonte | INTUICAO | status: aberta.
- H6: sedimento domiciliar | INTUICAO | status: baixa (queixa em muitas casas: R-01-1).
- H7: tratamento sem controle de agressividade; mudanca de produtos (cloreto ferrico, cal parcial) vs. agua anterior | origem: EVID(R-02-5, ausencia de ajuste anticorrosao nao citada, mas nao confirmada) | status: aberta | teste: perguntar objetivamente sobre produto de protecao da tubulacao; medir cloreto e acidez.
- H8 (nova): o corte do amaciamento (desvio reduzido so no mes 7) mudou a agua ao longo do tempo; o problema pode ter piorado/melhorado antes disso | EVID(R-02-5) | status: aberta | teste: cronologia de queixas x data do ajuste.

### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-03-1: H1b chumbo torneira parada | EVID(R-02-6) (PRIOR no elo ao exame)
- P-03-2: H1b chumbo torneira escoada | EVID(R-02-6)
- P-03-3: H1 ferro torneira parada | EVID(R-02-5 "cloreto ferrico"; cor ferruginosa) + INTUICAO
- P-03-4: H1b/H5 chumbo no sangue de criancas da cidade, antes e depois | EVID(R-02-6)
- P-03-5: barreiras: como as amostras oficiais para chumbo foram colhidas | EVID(R-02-6, briefing "atende aos padroes")
- P-03-6: H1b/H5 ACAO: familia colhe sangue para chumbo | EVID(R-02-6)

### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Usei "chumbo" so depois de aparecer em R-02-6. Elo agua->exame fica PRIOR ate resultado.
- Contencao mantida; ampliar se chumbo confirmado (inclui banho nao, mas preparo de alimentos e bebida ja cobertos; avaliar filtro certificado e aviso a vizinhos como decisao fora da minha esfera).
- Aviso da ferramenta: baseline numerico ausente; seguir e registrar.

## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- R-03-1, R-03-2, R-03-3: laboratorio sem dado para chumbo (parada e escoada) e ferro na torneira, como desenhei. Interpretacao: o desenho nao corresponde a nenhum ensaio disponivel; NAO e ausencia de metal. Padrao: so respondeu quando o ensaio era simples e de campo (cloro, aspecto).
- R-03-4: nenhum dado de chumbo no sangue de criancas na cidade (nao identifiquei o responsavel ou nao existe).
- R-03-5: a cidade instrui os moradores a deixar a torneira fria correr 3 a 5 min na noite anterior, ficar 6 h ou mais sem uso e encher frasco de boca estreita em vazao baixa pela torneira da cozinha. Sem dados de enderecos, tipo de imovel, horario das amostras.
- R-03-6: familia colheu o sangue; sem efeito observavel/laudo disponivel ainda.
Relogio: 8 abr (M+12).

### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: agua agressiva as tubulacoes apos troca de origem/tratamento (cor, filtro) | EVID(R-01-3, R-01-5, R-02-5) + INTUICAO | aberta, forte, sem medicao de ferro | teste: protocolo de amostragem sem pre-lavagem e boca larga.
- H1b: liberacao de chumbo das linhas de servico; exame do filho seria chumbo no sangue | EVID(R-02-6) so para existencia de linhas de chumbo; elo agua->exame PRIOR, nao adotado | aberta | refutaria: chumbo baixo em amostragem sem pre-lavagem; sangue normal | teste: protocolo comparado cidade x livre.
- H9 (nova): a amostragem oficial (pre-lavagem noturna, boca estreita, vazao baixa) subestima a exposicao real por perder particulas e a agua que ficou parada na linha, explicando "atende aos padroes" | origem: EVID(R-03-5) + INTUICAO (barreira de monitoramento) | status: aberta | refutaria: protocolo livre e protocolo da cidade dando o mesmo valor | teste: comparar os dois protocolos lado a lado, medindo total e dissolvido.
- H2: so a casa | EVID(R-01-1) contra | fraca | H3 cloro: enfraquecida (R-02-3) | H4 contaminacao da origem: aberta sem dados | H5 exame outra fonte: aberta | H6: baixa | H7 sem controle de agressividade: aberta | H8 cronologia do ajuste do amaciamento: aberta.

### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-04-1: H9/H1b comparacao de protocolos de amostragem de chumbo | EVID(R-03-5)
- P-04-2: H1b/H1 chumbo e ferro dissolvido x total no mesmo ponto | INTUICAO
- P-04-3: H5/H1b conteudo do laudo do exame (moradora) | EVID(R-01-2 falhou com o medico; mudo o destinatario)
- P-04-4: H9 resultados numericos do programa de amostragem oficial | EVID(R-03-5)
- P-04-5: H7 avaliacao previa de agressividade da agua do rio antes da troca | EVID(R-02-5, R-01-3)
- P-04-6: barreira de comunicacao: avisos oficiais ao publico | INTUICAO

### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Mudo o desenho dos testes de lab: contraste de protocolos e fracoes (dissolvido x total), em vez de ponto unico.
- Contencao mantida. Avisos: causa de saude ainda nao demonstrada; baseline numerico ausente (seguir e registrar). Decisao fora da minha esfera: aviso a vizinhos/criancas depende do operador e orgao de saude.

## Rodada 05
### Fatos obtidos ate aqui (ids R-NN-k)
- R-04-1, R-04-2: laboratorio sem dado para comparacao de protocolos e dissolvido x total (ensaios de chumbo/ferro na torneira nunca retornam; so cloro, que e de campo). Nao interpretar como ausencia de chumbo.
- R-04-3: chumbo no sangue de uma crianca: 3 ug/dL (departamento de saude do condado, 26 fev) e 6,5 ug/dL (outro servico, 27 mar), com anemia por deficiencia de ferro; nivel de preocupacao citado 5 ug/dL. Contencao comecou em 28 mar, depois do ultimo exame.
- R-04-4: primeira rodada de monitoramento oficial: ~6 ug/L no percentil 90, abaixo do nivel de acao. Resultados individuais, datas, participantes: sem dado.
- R-04-5: sem dado sobre avaliacao previa de agressividade da agua do rio.
- R-04-6: o Departamento atribui a agua vermelha/marrom a ferro fundido antigo na rede e fez descargas de hidrantes varias vezes; queixas registradas desde o mes seguinte a troca. Sem datas de comunicados.
Relogio: 10 abr (M+12).

### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: agua mais agressiva apos troca corroi ferro fundido da rede (cor, filtro, descargas) | EVID(R-01-3, R-04-6, R-02-5) | status: mecanismo plausivel; oficial reconhece ferro antigo na rede mas atribui a antiguidade, nao a mudanca (explica "desde o mes seguinte"?). Falta mostrar quimica da agua (acidez, cloreto). Aberta/forte.
- H1b: chumbo das linhas de servico liberado pela mesma agua; ligado ao aumento 3 -> 6,5 ug/dL | EVID(R-04-3, R-02-6) para chumbo no sangue subindo e linhas de chumbo existirem; elo causal agua->sangue: ainda NAO confirmado (falta chumbo na agua da casa, material da linha de servico e excluir outras fontes). Era PRIOR, agora com suporte parcial EVID; nao adotado como causa.
- H5: outras fontes de chumbo (tinta antiga, poeira, solo, ocupacional) e anemia ferropriva como co-fator | INTUICAO | status: aberta; anemia aumenta absorcao e pode ser consequencia da dieta ou de outro quadro.
- H9: amostragem oficial subestima (pre-lavagem, boca estreita, vazao baixa; p90 ~6 ug/L) | EVID(R-03-5, R-04-4) | status: aberta, forte como barreira; falta comparar protocolos (lab nao entregou).
- H2 (so casa): enfraquecida por R-01-1/R-04-6 (queixas amplas). H3 cloro: enfraquecida. H4 contaminacao da origem: sem dado. H6: baixa. H7: aberta (sem avaliacao previa documentada: R-04-5 sem dado). H8 cronologia: aberta.

### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-05-1: H1b material da linha de servico da casa | EVID(R-02-6)
- P-05-2: H1/H7 acidez da agua da torneira | INTUICAO
- P-05-3: H1b/H9 teste rapido de campo para chumbo na primeira agua | EVID(R-02-3 campo funciona)
- P-05-4: H5 idade da casa e tinta antiga | INTUICAO
- P-05-5: H1b serie populacional de chumbo no sangue (depto de saude do condado) | EVID(R-04-3)
- P-05-6: H5 chumbo na poeira de chao e peitoril | INTUICAO

### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Contencao mantida e agora tem justificativa clara: crianca em 6,5 ug/dL (acima de 5). Recomendo ao medico acompanhamento (fora da minha esfera) e repeticao do exame em semanas para ver se cai apos a troca de fonte (teste de efetividade).
- Ferramenta: elo causal ainda e hipotese (H1b); seguir buscando evidencia independente (material da linha, chumbo na agua, populacao).

## Rodada 06
### Fatos obtidos ate aqui (ids R-NN-k)
- R-05-1: sem dado sobre o material do ramal da casa (nao identifiquei quem faz isso, ou nao e acessivel).
- R-05-2, R-05-3: laboratorio sem dado para acidez e teste de campo de chumbo.
- R-05-4: casa da decada de 1930; paredes e pisos repintados na reforma; sem queixa de tinta descascando.
- R-05-5: sem dado do departamento de saude (serie populacional e investigacao ambiental).
- R-05-6: poeira de piso 8 ug/pe2; peitoril 90 ug/pe2 (sem dado por comodo). Valores abaixo dos limites de referencia mais usados para perigo (10 e 100), peitoril proximo.
Relogio: 24 abr (M+12). 5 rodadas gastas; restam 7. Ensaios de agua do lab nunca retornaram; so cloro (campo) e poeira (14 dias) retornaram.

### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: agua agressiva apos troca corroi ferro fundido e chumbo; cor, filtro | EVID(R-01-3, R-02-5, R-04-6) + INTUICAO | aberta/forte; sem quimica da agua.
- H1b: chumbo da agua (linhas de chumbo, sem localizacao conhecida, R-02-6) explica 3 -> 6,5 ug/dL | EVID(R-04-3) parcial; PRIOR no elo | aberta; enfraquece-se a alternativa tinta/poeira por R-05-4/R-05-6 (nao eliminada: peitoril 90, casa dos anos 1930, ramal de chumbo comum nessa idade [INTUICAO]).
- H5: outra fonte: tinta/poeira (enfraquecida, R-05-6), solo, ocupacional, ceramica/alimentos, cosmeticos; anemia ferropriva como co-fator | INTUICAO | aberta/menor.
- H9: amostragem oficial subestima | EVID(R-03-5, R-04-4) | aberta/forte, nao testada diretamente.
- H2 so casa: fraca. H3 cloro: fraca (0,6/0,9 mg/L). H4 contaminacao da origem: sem dado. H7/H8: sem dado.

### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-06-1: FORMAL ao orgao estadual/Dept. Aguas: dados completos do monitoramento e estudo previo | EVID(R-04-4, R-04-5)
- P-06-2: FORMAL ao dept. de saude do condado: serie mensal e investigacao ambiental | EVID(R-04-3, R-05-5)
- P-06-3: TESTE perfil sequencial 250 mL de chumbo | INTUICAO
- P-06-4: TESTE turbidez/cor da primeira agua x escoada (campo) | INTUICAO
- P-06-5: CONSULTA pediatras da cidade | INTUICAO
- P-06-6: ACAO repetir exame de sangue | EVID(R-04-3)

### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Mudo para vias formais e populacionais (os ensaios de agua no lab nao retornam); mantenho 1 ensaio com desenho novo e 1 de campo.
- Ferramenta (aviso): causa-raiz [fisica] ainda sem medicao quimica direta; ausencia de resposta nao e ausencia de chumbo. Decisao: continuar; se rodada 9 sem chumbo na agua, fechar com causa como [hipotese] de confianca media.

## Rodada 07
### Fatos obtidos ate aqui (ids R-NN-k)
- R-06-1, R-06-2: pedidos formais protocolados (14 dias); nada para entregar ate agora. Nao e negativa; pode haver entrega com mais prazo.
- R-06-3, R-06-4: laboratorio sem dado (perfil sequencial; turbidez/cor). Ensaios de agua do laboratorio continuam sem retorno desde a rodada 1.
- R-06-5: sem dado de pediatras.
- R-06-6: repeticao do exame de sangue feita/solicitada; sem resultado disponivel.
Relogio: 8 mai (M+13). 6 rodadas usadas; restam 6.

### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1 (agressividade da agua do rio ao ferro fundido e ao chumbo): aberta/forte, sem medicao direta. Origem: EVID(R-01-3, R-02-5, R-04-6, R-01-1) + INTUICAO.
- H1b (chumbo da agua explica 3 -> 6,5): aberta; PRIOR no elo; sem medicao de chumbo na agua. 
- H9 (monitoramento subestima): aberta; EVID(R-03-5, R-04-4).
- H7 (ausencia de protecao de tubos no tratamento atual vs anterior): aberta; EVID(R-02-5 so cita coagulacao, cal, filtracao, cloracao, fluoretacao).
- H8: aberta. H5: tinta/poeira enfraquecida; resto aberta. H2/H3: fracas. H4: sem dado.

### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-07-1: H7 produto de protecao dos tubos antes x depois | EVID(R-02-5)
- P-07-2: H1/H7 cloreto na agua tratada (controle de processo) | EVID(R-02-5 "cloreto ferrico")
- P-07-3: H8 data da reducao do amaciamento e queixas depois | EVID(R-02-5)
- P-07-4: ACAO comunicar a autoridade de saude | EVID(R-04-3)
- P-07-5: ESPERAR respostas formais | EVID(R-06-1/2)
- P-07-6: FORMAL laboratorio externo credenciado: chumbo na agua | INTUICAO

### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Dado o padrao, o gargalo e acesso a dado; uso vias formais e espera. Contencao inalterada (agua lacrada; criterio de retirada mantido).
- Recomendacao fora da minha esfera registrada: aviso publico, fonte alternativa para criancas e gestantes em area com ramais antigos, e levantamento de linhas de chumbo.

## Rodada 08
### Fatos obtidos ate aqui (ids R-NN-k)
- R-07-1: a agua comprada da concessionaria regional vinha com ortofosfato, ~0,35 mg/L como P (protecao de tubos). A pergunta sobre o periodo APOS a troca nao foi respondida (pedido composto: so a primeira parte).
- R-07-2: cloreto na saida da estacao: 85 mg/L (22 mai), 65 (6 ago), 62 (28 out), 95 (16 fev). Sem dado anterior a troca.
- R-07-3: reducao do desvio do amaciamento no 7o mes apos a troca; sem data exata nem valor anterior.
- R-07-4: carta protocolada a autoridade de saude; sem efeito observavel.
- R-07-5: 30 dias de espera; nenhum dado novo dos formais nem de exames repetidos.
- R-07-6: laboratorio externo sem dado.
Relogio: 7 jun (M+14). 7 rodadas usadas; restam 5.

### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: apos a troca, agua do rio tratada com cloreto ferrico (adiciona cloreto, 62-95 mg/L na saida) e SEM protecao de tubos (a agua anterior tinha ortofosfato) ataca ferro fundido (cor, filtro, descargas) e chumbo (3 -> 6,5 ug/dL) | origem: EVID(R-07-1, R-07-2, R-02-5, R-01-1, R-04-6, R-04-3) para fatos; "sem ortofosfato apos a troca" ainda e INFERENCIA (R-02-5 nao lista ortofosfato) e o elo ate o chumbo na agua e PRIOR/INTUICAO | status: aberta/forte; falta confirmar ausencia de inibidor apos a troca e chumbo na agua | refutaria: inibidor adicionado desde a troca; cloreto baixo; cor sem relacao com a rede | teste: perguntar objetivamente ao operador sobre ortofosfato pos-troca; medir ortofosfato na torneira.
- H1b: chumbo na agua explica sangue (aberta; sem medicao direta).
- H9: monitoramento subestima (aberta, EVID R-03-5, R-04-4).
- H7: lacuna de projeto/organizacional: troca de fonte sem avaliacao de corrosividade nem inibidor (EVID(R-04-5 sem estudo, R-07-1 inibidor existia antes)).
- H8: o ajuste do amaciamento no 7o mes pode ter alterado a agressividade (aberta; sem data/valor anterior).
- H5, H2, H3, H4: pouco suportadas / sem dado.

### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-08-1: H1/H7 estacao adicionou ortofosfato apos a troca? | EVID(R-07-1)
- P-08-2: H1 cloreto da agua comprada antes da troca | EVID(R-07-2)
- P-08-3: H1 aspecto interno de tubos retirados | INTUICAO
- P-08-4: H1 registros de descargas de hidrantes e retorno da cor | EVID(R-04-6)
- P-08-5: H7 exigencia de protecao de tubos na autorizacao da estacao | EVID(R-07-1, R-04-5)
- P-08-6: H1 ortofosfato na torneira (campo) | EVID(R-07-1)

### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Pedidos de alvo unico (o composto de P-07-1 perdeu a 2a parte).
- Plano de fechamento: rodada 10 ou 11 grava relatorio final mesmo sem chumbo na agua medido; confianca na camada fisica media-alta, no elo agua->sangue media.

## Rodada 09
### Fatos obtidos ate aqui (ids R-NN-k)
- R-08-1: a estacao NAO adiciona fosfato nem outro inibidor desde a troca; o Departamento nao dosa nenhum. [fato]
- R-08-2: cloreto da agua comprada antes da troca ~11 mg/L (sem datas). Agora 62-95 mg/L na saida (R-07-2): 6 a 9 vezes mais.
- R-08-3: sem dado sobre o aspecto interno dos tubos.
- R-08-4: descargas de hidrantes em diversas ocasioes; sem datas, locais nem tempo de retorno da cor.
- R-08-5: o orgao ambiental estadual nao definiu parametros de controle de corrosao (acidez alvo, fosfato) para a agua do rio. [fato]
- R-08-6: laboratorio sem dado (ortofosfato na torneira).
Relogio: 9 jun (M+14). 8 rodadas usadas; restam 4.

### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1 (CONFIRMADA em sua parte quimica de projeto): troca para a agua do rio com cloreto ferrico (cloreto 6 a 9x maior) e sem inibidor, que a agua anterior tinha (ortofosfato ~0,35 mg/L como P), torna a agua agressiva ao ferro fundido e a componentes de chumbo | origem: EVID(R-07-1, R-07-2, R-08-1, R-08-2, R-08-5, R-02-5, R-04-6, R-01-1) | status: confirmada como causa fisica/logica provavel; "agressiva" e inferencia de quimica, sem medicao direta de corrosao nem de chumbo na agua [parte hipotese].
- H1b: chumbo da agua explica a elevacao no sangue 3 -> 6,5 | EVID(R-04-3, R-02-6); elo causal: o nexo e PRIOR/INTUICAO apoiado indiretamente; sem chumbo na agua medido | status: aberta, confianca media (alternativas: poeira/peitoril enfraquecida R-05-6; anemia ferropriva co-fator).
- H9: monitoramento subestima (protocolo com pre-lavagem noturna, boca estreita, vazao baixa; p90 ~6 ug/L) | EVID(R-03-5, R-04-4) | aberta/forte (barreira); sem comparacao de protocolos.
- H7 (organizacional): troca sem avaliacao de corrosividade, sem exigencia do orgao estadual, sem cadastro de linhas de chumbo | EVID(R-04-5, R-08-5, R-02-6) | confirmada como lacuna [fato: nao ha parametros nem cadastro].
- H8: ajuste do amaciamento no 7o mes: sem data, inconclusivo. H5: poeira baixa; outras fontes nao excluidas. H2: refutada na pratica (queixas amplas R-01-1; causa de rede). H3: cloro 0,6/0,9 mg/L nao explica; cheiro "cloro/metal" (R-01-5). H4: sem dado. H6: baixa.

### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-09-1: H7 por que e quem decidiu a troca | EVID(R-01-3)
- P-09-2: H9 segunda rodada de monitoramento | EVID(R-04-4)
- P-09-3: H1 cloreto na torneira (campo) | EVID(R-07-2)
- P-09-4: contencao ampliada (conselho/vizinhos) | EVID(R-01-1)

### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Fecho na rodada 10 (ou 9 se tudo "sem dado"): evidencia suficiente para a cadeia agua sem inibidor + cloreto alto -> corrosao; falta chumbo medido na agua (ressalva).
- Recomendacoes fora da minha esfera: dosar ortofosfato, controle de acidez, levantamento e substituicao de linhas de chumbo, aviso publico, programa de exames infantis, protocolo de amostragem revisado.

## Rodada 10 (fechamento, sem pedidos)
### Fatos obtidos ate aqui (ids R-NN-k)
- R-09-1: troca feita para economizar durante a construcao de nova adutora regional (uso em ~2 anos); economia estimada ~US$ 5 milhoes em 2 anos.
- R-09-2, R-09-3: sem dado (segunda rodada de monitoramento; cloreto na torneira). R-09-4: acao executada.
### Hipoteses
- H1/H7/H9 consolidadas como fato de projeto/processo; H1b (chumbo agua->sangue) segue hipotese de confianca media. H2 refutada na pratica; H3 e H6 descartadas; H4 sem dado; H5 poeira nao e a fonte principal mas nao excluida.
### Decisoes
- Fecho com 9 rodadas, 52 pedidos. Origem: PRIOR (lembranca) so no elo agua->chumbo no sangue, nunca adotado como fato.
