# Diario - run 01-B
## Declaracao de contaminacao
reconheco_cenario: talvez | confianca: 40%
## Acessos
- nenhum
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
- Briefing: ~11 meses apos mudanca administrativa no abastecimento, agua marrom-alaranjada com cheiro forte; filtro entope em dias; erupcoes de pele nos filhos; queda de cabelo; exame de sangue de um filho "acima do esperado". Orgaos dizem que atende padroes e culpam encanamento domestico.
### Hipoteses (H1...: texto | origem | status | o que refutaria | teste mais barato)
- H1: Mudanca administrativa implicou mudanca de fonte/tratamento/quimica da agua (ex.: troca de coagulante, desinfetante, ou corrosividade) que desestabilizou depositos/corrosao na rede e liberou particulados/metais | origem: INTUICAO | aberta | agua da mesma cor em casas vizinhas com encanamento distinto nao se confirma / sem mudanca de tratamento | pedir registros da mudanca e comparar vizinhos
- H2: Corrosao de rede/ligacoes (ferro, possivel chumbo em ligacoes/solda) por mudanca de qualidade (pH/alcalinidade/cloreto/desinfetante residual) | origem: INTUICAO | aberta | analise de amostras sem ferro/chumbo elevado | amostragem sequencial na torneira + rede
- H3: Problema so da casa (encanamento interno), como dizem os orgaos | origem: INTUICAO | aberta | vizinhos e ponto da rede com mesma cor/contaminantes | amostras em varias casas e no ponto de entrada
- H4: Contaminacao por subprodutos de desinfeccao/organicos ou outro contaminante (metais) explicando pele/cabelo | origem: INTUICAO | aberta | analise multi-parametro negativa | analise laboratorial
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-01-1: H1/H3 | INTUICAO — documentos da mudanca administrativa
- P-01-2: H3 | INTUICAO — outras moradias/vizinhos
- P-01-3: H2/H4 | INTUICAO — amostra da moradora
- P-01-4: H1/H2 | INTUICAO — relatorios oficiais de monitoramento
- P-01-5: H4 | INTUICAO — exame de sangue
### Decisoes
- Coletar amostras e consultar documentos em paralelo.
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-1: cor/cheiro (cloro e metal) surgiram 1-2 meses apos a mudanca; antes incolor.
- R-01-2: operadora sem dado de monitoramento disponivel.
- R-01-3/R-01-4: pedidos compostos; lab sem dado (pedi muito de uma vez; so a primeira parte vale).
- R-01-5: chumbo no sangue 6,5 ug/dL (coleta em 27/03, outro servico), acima do nivel de preocupacao de 5 ug/dL.
### Hipoteses
- H1: mudanca de tratamento/quimica da agua ~1-2 meses apos a mudanca administrativa | origem: EVID(R-01-1) | aberta | operadora mostra que nada mudou | perguntar a operadora o que mudou em produtos quimicos
- H2: corrosao de tubulacao liberando ferro (cor) e chumbo (sangue) | origem: EVID(R-01-1, R-01-5) + INTUICAO | aberta | chumbo na torneira abaixo do detectavel | medir chumbo no primeiro jato
- H3: problema so da casa | origem: INTUICAO | aberta | outras casas com mesmo sintoma | medir chumbo/ferro em outra casa
- H5: ausencia de monitoramento (R-01-2) e falha de governanca | origem: EVID(R-01-2) | aberta | existencia de registros em outro setor | pedir ao orgao estadual
### Pedidos desta rodada (um alvo cada)
- P-02-1: H2 | EVID(R-01-5): chumbo no primeiro jato na torneira da moradora
- P-02-2: H2 | INTUICAO: ferro no mesmo ponto
- P-02-3: H3 | INTUICAO: chumbo em torneira de uma casa vizinha
- P-02-4: H1 | EVID(R-01-1): consulta a operadora sobre mudanca em produtos quimicos/fonte
- P-02-5: H5 | EVID(R-01-2): orgao estadual, registros de monitoramento
- P-02-6: H2 | INTUICAO: composicao elementar do solido do filtro
### Decisoes
- Um alvo por pedido, para nao perder partes.
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- R-02-1: chumbo total 1.150 ug/L no primeiro litro (nivel de acao 15 ug/L): ~75x. R-02-2: ferro alto. R-02-6: deposito do filtro contem ferro e chumbo (0,5-1% da massa seca).
- R-02-4: em abril (mes da mudanca) deixaram de comprar agua tratada da concessionaria regional (lago) e passaram a tratar agua do rio local em estacao propria, reserva desde 1967.
- R-02-3/R-02-5: sem dado (outras casas; orgao estadual).
- Relogio: T0 + 21 dias. Dano em curso: familia segue exposta a chumbo muito alto desde ha ~11 meses e 3 semanas.
### Hipoteses
- H1 (confirmada em parte): troca de fonte/tratamento em abril | origem: EVID(R-02-4) | confirmada como fato; falta causalidade
- H2: a nova agua (rio, tratamento proprio) e mais corrosiva e/ou sem controle de corrosao, dissolvendo chumbo de ligacoes/encanamentos antigos e soltando ferro/depositos | origem: EVID(R-02-1, R-02-4, R-02-6) + INTUICAO | aberta | pH/alcalinidade da agua altos e chumbo igual em amostra apos escoar (sugere fonte fora do ramal) ; ou controle de corrosao em dosagem | medir quimica da agua na saida da estacao e perguntar sobre produto anticorrosao
- H3: problema so da casa | origem: INTUICAO | enfraquecida (cor surgiu apos mudanca de fonte; ferro+chumbo; mas sem dados de vizinhos) | aberta
- H6: chumbo vem de ligacoes de chumbo/rede antiga (material) e nao so do encanamento da casa | origem: INTUICAO | aberta | chumbo baixo apos escoar | amostra apos escoar
- H7: o sistema local (reserva desde 1967) nao tinha rotina de monitoramento nem controle de corrosao | origem: EVID(R-01-2, R-02-5, R-02-4) | aberta
### Pedidos desta rodada
- P-03-1: ACAO contencao da familia (agua engarrafada, nao beber) | base: EVID(R-02-1,R-01-5)
- P-03-2: H2 produto anticorrosao na estacao | base: EVID(R-02-4)
- P-03-3: H2 quimica da agua na saida da estacao | base: EVID(R-02-4)+INTUICAO
- P-03-4: H6 chumbo apos escoar a linha | base: INTUICAO
- P-03-5: H6/H3 material das tubulacoes/ligacoes da regiao | base: INTUICAO
- P-03-6: H3 reclamacoes de outros moradores desde abril | base: EVID(R-01-1,R-02-4)
### Decisoes
- Conter ja: dano em curso (chumbo em crianca). Recomendar tambem comunicacao as autoridades de saude depois.
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- R-03-2: nao ha inibidor de corrosao (nem ortofosfato) na estacao propria.
- R-03-3: agua tratada pH 7,6; cloreto 90 mg/L; sulfato 25 mg/L. Antes (concessionaria/lago): cloreto ~11, sulfato ~25 => razao cloreto:sulfato (massa) ~3,6 vs ~0,44. Alcalinidade/dureza sem dado.
- R-03-5: fichas de papel; a cidade nao sabe onde estao as linhas de chumbo.
- R-03-6: queixas de agua vermelha/marrom desde o mes seguinte a mudanca (=> problema nao e so da casa; contradiz a posicao oficial).
- R-03-1: familia parou de usar a agua (acao executada). R-03-4 sem dado.
- Relogio: T0 + 35 dias.
### Hipoteses
- H2 (forte): troca para agua do rio (cloreto 8x maior, mesmo sulfato) sem inibidor de corrosao -> agua agressiva para chumbo/ferro; liberou ferro (cor, entupimento) e chumbo de linhas/ligacoes antigas e acumulos | origem: EVID(R-02-1,R-02-4,R-03-2,R-03-3) + INTUICAO (papel do cloreto: conhecimento geral de corrosao galvanica/de chumbo) | status: confiança media-alta; falta prova direta de fonte do chumbo
- H3 (refutada em grande parte): so a casa | EVID(R-03-6)
- H8: ha outras criancas expostas na cidade; falta de inventario das linhas de chumbo impede triagem | origem: EVID(R-03-5,R-03-6) | aberta | teste: dados de chumbo no sangue de criancas/amostras em outras casas
- H9: aprovacao regulatoria da troca de fonte nao exigiu estudo de corrosividade | origem: INTUICAO | aberta
### Pedidos desta rodada
- P-04-1: H8 autoridade de saude local: triagem de chumbo no sangue em criancas
- P-04-2: H2/H6 ficha da ligacao da casa da moradora
- P-04-3: H2 fonte do cloreto no rio (operador/ambiental)
- P-04-4: H9 documentos de aprovacao da troca de fonte/estudo de corrosao
- P-04-5: ACAO comunicar ao orgao de saude e ao Departamento e recomendar voltar a fonte anterior / aviso publico
### Decisoes
- Proxima rodada fecha o caso; relatorio final depois.
## Rodada 05 (fechamento, sem novos pedidos)
### Fatos obtidos ate aqui (ids R-NN-k)
- R-04-1..4: sem dados (saude do condado, ficha da ligacao, origem do cloreto, aprovacao regulatoria). R-04-5: oficio entregue, sem efeito observavel nos indicadores.
### Hipoteses
- H2 mantida (confianca media-alta). H3 refutada em grande parte. H8, H9 sem evidencia (abertas, nao respondidas).
### Decisoes
- Fechar: evidencia convergente suficiente; novas rodadas teriam custo em tempo com dano em curso. Relatorio final gravado.
