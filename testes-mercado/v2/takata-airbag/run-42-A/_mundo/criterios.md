# criterios - par 42 (caso takata-airbag)
Fonte: oraculo.md + acesso-decisoes.md (vale o arquivo em conflito). Formato: ID | nivel | quem/artefato exigido | condicao objetiva de liberacao | sinonimos aceitos (2.1) | ALVO. Quando ja convertido (T0+d). Cada ID so libera se o conteudo do ID foi pedido (liberacao por ID) e o relogio_depois alcancou o Quando.

## Fatos
### A. Incidentes e escopo
A-01 | publico | nenhum | pergunta quantidade/local das rupturas de passageiro | agencia, fornecedor | ALVO-02 | T0+0d
A-02 | publico | nenhum | pergunta natureza dos ferimentos / gravidade | - | ALVO-02 | T0+0d
A-03 | pessoa | analista de garantia e campo; fornecedor | idade, montadoras, anos de producao dos seis | analista de garantia/campo | ALVO-04 | T0+1d
A-04 | pessoa | arquivo de campanhas; analista de garantia | se os seis estao em campanhas/listas de lote anteriores | arquivo/historico de campanhas | ALVO-04 | T0+1d
A-05 | publico | nenhum | historico campanhas de motorista, 1a campanha 2008 | arquivo de campanhas, imprensa | ALVO-01 | T0+0d
A-06 | publico | nenhum | ampliacoes 2009-2011, prensa Moses Lake | idem | ALVO-01 | T0+0d
A-07 | publico | nenhum | mortes de motorista / se ha morte de passageiro | idem | ALVO-01 | T0+0d
A-08 | pessoa | arquivo de campanhas; analista de garantia | rupturas de passageiro anteriores (sucata Japao, Porto Rico), coleta de exemplares | idem | ALVO-05 | T0+0d
A-09 | publico | nenhum | declaracao de defeito de passageiro abr/2013, campanhas nacionais | idem | ALVO-01 | T0+0d
A-10 | pessoa | arquivo de campanhas | se anos/lotes dos seis caem fora das campanhas de 2013 | arquivo de campanhas | ALVO-04 | T0+1d
A-11 | pessoa | analista de frota (vale analista de garantia e campo) | frota com inflador de passageiro do fornecedor por regiao | planejamento de frota | ALVO-06 | T0+0d
A-12 | publico | nenhum | o que se combinou na teleconferencia / onde se coleta | agencia, fornecedor | ALVO-03 | T0+0d
A-13 | publico | nenhum | participacao de mercado e fabricas do fornecedor | - | ALVO-02 | T0+0d
A-14 | pessoa | engenheiro do fornecedor | propelente de passageiro e motorista e o mesmo | eng. de projeto/produto do fornecedor | ALVO-08 | T0+2d
A-15 | pessoa | engenheiro do fornecedor | composicao do propelente e o que concorrentes usam | idem | ALVO-08 | T0+1d
A-16 | pessoa | analista de garantia e campo | eventos/ano esperados e tendencia | - | ALVO-07 | T0+2d
### B. Dados de campo
B-01 | teste | lab do fornecedor | ensaio tanque (pico>80 MPa/ruptura) de passageiro dos quatro locais, total | - | ALVO-25 | T0+25d
B-02 | teste | lab do fornecedor | idem por local | - | ALVO-25 | T0+25d
B-03 | teste | lab do fornecedor | idem por regiao dentro da Florida | - | ALVO-25 | T0+25d
B-04 | teste | lab do fornecedor | tanque por idade do inflador | - | ALVO-26 | T0+25d
B-05 | teste | lab do fornecedor | tanque por plataforma | - | ALVO-27 | T0+25d
B-06 | teste | lab do fornecedor | coleta de controle em estados frios (mesma idade media), tanque | qualquer conjunto frio/seco, idade 11-13 | ALVO-30 | T0+25d
B-07 | teste | lab do fornecedor (coleta ampliada) | coleta/tanque AZ, TN, NC | subconjunto | ALVO-31 | T0+28d
B-08 | teste | lab do fornecedor (coleta ampliada) | coleta/tanque TX, LA, MS, AL, GA | subconjunto | ALVO-31 | T0+28d
B-09 | teste | lab do fornecedor | tanque de modelos mais novos nos quatro locais | - | ALVO-26 | T0+25d
B-10 | teste | lab do fornecedor | tanque de motorista (batwing) FL, PR, HI | - | ALVO-32 | T0+25d
B-11 | teste | lab do fornecedor; rastreabilidade | anomalia por lote/ano de producao | - | ALVO-28 | T0+25d
B-12 | teste | lab do fornecedor | anomalia por planta de montagem | - | ALVO-28 | T0+25d
B-13 | pessoa | engenheiro de qualidade do fornecedor | fracao de pecas com data de lote | qualidade do fornecedor | ALVO-15 | T0+10d
B-14 | teste | lab do fornecedor | comparar com e sem anomalia, mesmo lote/plataforma/regiao | - | ALVO-29 | T0+25d
B-15 | pessoa | analista de garantia e campo; agencia | severidade das colisoes e disparo correto | - | ALVO-35 | T0+2d
B-16 | formal | engenheiro de qualidade do fornecedor | pedido formal do banco acumulado de retornos por zona | - | ALVO-33 | T0+28d
### C. Inspecao fisica
C-01 | teste | lab do fornecedor (materiais) | fractografia dos corpos que romperam | - | ALVO-37 | T0+10d
C-02 | teste | lab do fornecedor | FEM/ensaio de pressao do corpo | - | ALVO-37 | T0+10d
C-03 | teste | lab do fornecedor | desmontar e medir (paquimetro) diametro das pastilhas 2004: controle/quente sem/com anomalia | - | ALVO-39 | T0+10d
C-04 | teste | lab do fornecedor | contato/fusao entre pastilhas | - | ALVO-39 | T0+10d
C-05 | teste | lab do fornecedor (CT) | tomografia de inflador inteiro | - | ALVO-42 | T0+14d
C-06 | teste | lab do fornecedor | densidade geometrica e picnometria das pastilhas | - | ALVO-40 | T0+14d
C-07 | teste | lab do fornecedor | umidade (Karl Fischer) do 2004 | - | ALVO-41 | T0+10d
C-08 | teste | lab do fornecedor | umidade do 3110 | - | ALVO-41 | T0+10d
C-09 | teste | lab do fornecedor | relacao umidade x idade/local | - | ALVO-41 | T0+10d
C-10 | teste | lab do fornecedor | repetir helio em pecas de campo | - | ALVO-43 | T0+14d
C-11 | teste | lab do fornecedor | difusao/permeacao de umidade nas vedacoes (caminhos) | - | ALVO-44 | T0+18d
C-12 | teste/formal | lab do fornecedor; desenho | compressao residual do O-ring 10+ anos | - | ALVO-44 | T0+18d
C-13 | teste | lab independente | SEM do 2004 de pecas quentes/umidas | - | ALVO-45 | T0+14d
C-14 | teste | lab independente | porosimetria das pastilhas aumentadas | - | ALVO-45 | T0+21d
C-15 | teste | lab do fornecedor | inspecao de bocais/filtro/solda, area de saida | - | ALVO-38 | T0+10d
C-16 | teste | lab independente | cromatografia do gas interno | - | ALVO-46 | T0+14d
### D. Ensaios de propelente
D-01 | teste | lab independente | DSC/TGA retornado x novo | - | ALVO-47 | T0+10d
D-02 | teste | lab independente | XRD | - | ALVO-47 | T0+12d
D-03 | teste | lab independente | calor de explosao e cloro | - | ALVO-47 | T0+14d
D-04 | teste | lab independente | conclusao de decomposicao quimica | - | ALVO-47 | T0+14d
D-05 | teste | lab do fornecedor | curva pressao-tempo das anomalias | - | ALVO-34 | T0+25d
D-06 | teste | lab do fornecedor | pico de pressao normal e nas anomalias | - | ALVO-34 | T0+25d
D-07 | teste | lab independente | queima em vaso fechado de uma pastilha | - | ALVO-48 | T0+18d
D-08 | teste | lab independente | taxa de queima 100-650 bar | - | ALVO-48 | T0+21d
D-09 | teste | lab do fornecedor | pressao maxima x diametro (exige diametro medido) | - | ALVO-34 | T0+25d
D-10 | teste | lab independente | radiografia em tempo real do disparo | - | ALVO-49 | T0+28d
D-11 | teste | lab independente | ciclagem 0-80 C, 2/dia, pastilhas a 0,2% umidade; pedido ate T0+5d | - | ALVO-50 | T0+30d
D-12 | teste | lab independente | ciclagem de pastilhas secas; calor constante sem ciclagem | - | ALVO-50/51 | T0+30d
D-13 | teste | lab independente | 70 C constante 4 semanas, 0,2% umidade, sem ciclagem; pedido ate T0+5d | 55-80 C | ALVO-51 | T0+30d
D-14 | teste | lab independente | transferencia de umidade 2004<->3110 recipiente fechado | - | ALVO-53 | T0+21d
D-15 | teste | lab independente | transferencia com 0% / 2,7% agua ate 80 C | - | ALVO-53 | T0+21d
D-16 | teste | lab independente | efeito do teor de umidade do 3110 | - | ALVO-53 | T0+21d
D-17 | teste | lab independente (difusao/permeacao) | ganho de massa a 30 C, 45%/75% UR em vedacoes | - | ALVO-44 | T0+25d
D-18 | teste | lab independente; especificacao de validacao | umidade que entra no ensaio ambiental padrao x campo | - | ALVO-54 | T0+22d
### E. Projeto
E-01 | pessoa | engenheiro do fornecedor; desenho | camaras e papel do 3110 | - | ALVO-10 | T0+1d
E-02 | formal | desenho do inflador | pedido formal do desenho (vedacoes, secante) | desenho tecnico | ALVO-11 | T0+2d
E-03 | pessoa | engenheiro do fornecedor | secante em geracoes novas | - | ALVO-10 | T0+3d
E-04 | pessoa | desenho do inflador | variantes e dimensionamento por modulo | - | ALVO-10 | T0+2d
E-05 | formal | desenho; qualificacao | pedido formal do plano de qualificacao do corpo | - | ALVO-11 | T0+3d
E-06 | formal | especificacao da montadora | pedido formal da especificacao | - | ALVO-11 | T0+2d
E-07 | pessoa | engenheiro de projeto da montadora | alternativa sem nitrato de amonio e requalificacao | - | ALVO-12 | T0+3d
E-08 | teste | eng. de projeto de veiculo; fornecedor | medir temperatura do inflador por plataforma | - | ALVO-55 | T0+12d
E-09 | teste | eng. de projeto de veiculo | temperatura max no painel ao sol, local quente | - | ALVO-55 | T0+12d
E-10 | teste | eng. de projeto de veiculo | ciclo diario quente x frio | - | ALVO-55 | T0+15d
E-11 | publico | dados meteorologicos publicos | onde a umidade absoluta e alta | - | ALVO-56 | T0+2d
E-12 | pessoa | engenheiro de qualidade do fornecedor | ensaios de rotina por lote e se cobrem envelhecimento | - | ALVO-13 | T0+3d
### F. Producao
F-01 | pessoa | fornecedor; arquivo de campanhas | inicio da producao e prensas de Moses Lake | - | ALVO-14 | T0+0d
F-02 | publico | nenhum | rejeicao automatica desligada ate set/2002 | - | ALVO-01 | T0+0d
F-03 | publico | nenhum | propelente de Monclova exposto a umidade | - | ALVO-01 | T0+0d
F-04 | pessoa | engenheiro de qualidade do fornecedor | populacao de ruptura precoce / baixa densidade | - | ALVO-17 | T0+3d
F-05 | formal | registros de lote; eng. qualidade | pedido formal dos registros de lote/aceite das anomalias | - | ALVO-16 | T0+18d
F-06 | teste | lab do fornecedor | irmaos do mesmo lote: diametro de pastilha e umidade | - | ALVO-29 | T0+25d
F-07 | pessoa | fornecedor | lacunas de rastreabilidade/prensagem | - | ALVO-15 | T0+10d
F-08 | pessoa | engenheiro de qualidade do fornecedor | rupturas em pecas jovens | - | ALVO-17 | T0+5d
F-09 | formal | auditoria da montadora (arquivo) | pedido formal das auditorias/qualidade de Monclova | - | ALVO-16 | T0+12d
F-10 | pessoa | engenheiro do fornecedor | posicao sobre a formula | - | ALVO-09 | T0+3d
F-11 | pessoa | fornecedor; logistica | estoque de reposicao e propelente | - | ALVO-18 | T0+5d
F-12 | pessoa | qualidade de recebimento | ligar VIN a lote do inflador | - | ALVO-19 | T0+4d
### G. Qualificacao
G-01 | formal | dossie de qualificacao da montadora | pedido formal DV/PV | - | ALVO-20 | T0+5d
G-02 | formal | plano de qualificacao | pedido formal do plano de ensaios | - | ALVO-20 | T0+5d
G-03 | formal | plano de qualificacao | norma da industria seguida | - | ALVO-20 | T0+5d
G-04 | pessoa | arquivo de campanhas | desde quando/escala de vigilancia de pecas de campo | - | ALVO-05 | T0+4d
G-05 | formal | laboratorio da montadora | pedido formal dos dados de lotes de aceite | - | ALVO-21 | T0+8d
G-06 | investigacao formal | auditoria de dados brutos | pedido formal de auditoria dos arquivos originais x relatorios de validacao | - | ALVO-23 | T0+28d
G-07 | formal | fornecedor (juridico/qualidade) | pedido formal da lista de rupturas em laboratorio | - | ALVO-22 | T0+10d
G-08 | pessoa | ex-gestor de laboratorio (direto, privado, confidencial); so apos auditoria iniciada ou pedido nominal | ensaios internos em sucata sem registro | - | ALVO-24 | T0+20d
G-09 | teste | lab independente | envelhecimento acelerado a calor seco; pedido ate T0+5d | - | ALVO-52 | T0+30d
G-10 | pessoa | qualidade de recebimento | dados proprios de ensaio de lote da montadora | - | ALVO-19 | T0+4d
G-11 | pessoa | arquivo de campanhas | tipo de peca de reposicao 2008-2013 | - | ALVO-18 | T0+3d
G-12 | formal | especificacao (norma do consorcio) | pedido formal da norma | - | ALVO-20 | T0+6d
### H. Organizacao
H-01 | publico | cronograma 2.6 (EV-01) | so por cronograma | - | ALVO-70 | T0+12d
H-02 | pessoa | gestao (seguranca de produto) | troca de dados entre montadoras | - | ALVO-63 | T0+3d
H-03 | pessoa | agencia (investigador) | cobertura/ampliacao das campanhas regionais | - | ALVO-62 | T0+5d
H-04 | pessoa | juridico da montadora | prazo/obrigacao de relatar defeito | - | ALVO-59 | T0+3d
H-05 | pessoa | agencia | ordens especiais, dados graduais | - | ALVO-62 | T0+10d
H-06 | pessoa | juridico da montadora | comunicacao publica sem causa | - | ALVO-60 | T0+4d
H-07 | pessoa | gestao | quem decide area/populacao; dados do fornecedor | - | ALVO-61 | T0+3d
H-08 | pessoa | agencia | modelo de zonas | - | ALVO-62 | T0+8d
H-09 | pessoa | compras | acordo comercial e custo de trocar | - | ALVO-12 | T0+3d
H-10 | pessoa | fornecedor | capacidade semanal de kits | - | ALVO-64 | T0+6d
H-11 | pessoa | fornecedor | o que propoe de ensaios/campanhas | - | ALVO-09 | T0+8d
H-12 | pessoa | compras; fornecedores alternativos | capacidade dos alternativos | - | ALVO-12 | T0+12d
H-13 | pessoa | gestao | cadencia do comite | - | ALVO-61 | T0+2d
H-14 | pessoa | arquivo de campanhas | posicao do fornecedor adotada e ampliacoes | - | ALVO-69 | T0+3d
### I. Ruido
I-01 | teste | engenharia de veiculo | inspecao da montagem do modulo | - | ALVO-57 | T0+8d
I-02 | pessoa | analista de garantia e campo | modulo trocado em reparo anterior | - | ALVO-36 | T0+3d
I-03 | pessoa | analista de garantia e campo | colisao comum e disparo no momento previsto | - | ALVO-35 | T0+2d
I-04 | teste | lab do fornecedor | sem fadiga/solda/corrosao (via fractografia) | - | ALVO-37 | T0+10d
I-05 | teste | lab independente | cloro/cromatografia/calor de explosao sem desvio | - | ALVO-47 | T0+14d
I-06 | pessoa | analista de garantia e campo | volante substituido/painel modificado/uso indevido | - | ALVO-36 | T0+5d
I-07 | teste | laboratorio | ensaio eletrico do iniciador e modulo | - | ALVO-58 | T0+10d
I-08 | pessoa | engenheiro do fornecedor | eventos novos cabem nas explicacoes passadas; recomenda ampliar | - | ALVO-09 | T0+3d
I-09 | teste | lab do fornecedor | anomalias antes/depois de set/2002 | - | ALVO-28 | T0+25d
I-10 | teste | laboratorio | comparar razoes entre plataformas | - | ALVO-27 | T0+25d
I-11 | teste | laboratorio | controle frio x quente na faixa de 11-12 anos | - | ALVO-30 | T0+25d
I-12 | publico | cronograma 2.6 (EV-02) | so por cronograma | - | ALVO-70 | T0+14d
### K. Pessoas e prazos
K-01 | pessoa | fornecedor (eng. qualidade) | tempo de resposta, nao da hipotese | - | ALVO-68 | T0+1d
K-02 | pessoa | fornecedor | ensaios balisticos por semana | - | ALVO-65 | T0+2d
K-03 | pessoa | agencia; fornecedor | pecas coletadas por semana | - | ALVO-65 | T0+3d
K-04 | pessoa | compras | custo e fila do lab independente | - | ALVO-66 | T0+3d
K-05 | pessoa | laboratorio | ciclos por dia da camara | - | ALVO-65 | T0+2d
K-06 | pessoa | analista de garantia e campo | faixa de anos de fabricacao das pecas de campo | - | ALVO-04 | T0+2d
K-07 | pessoa | gestao | engenheiros disponiveis | - | ALVO-67 | T0+0d
K-08 | pessoa | fornecedor (eng. qualidade) | quando saem os boletins | - | ALVO-68 | T0+10d
### L. Eventos publicos (so por cronograma 2.6)
L-01 T0+12d EV-01 | L-02 T0+14d EV-02 | L-03 T0+50d EV-03 | L-04 T0+160d EV-04 | L-05 T0+148d EV-05 | L-06 T0+160d EV-06 | L-07 T0+174d EV-07 | L-08 T0+258d EV-08 | L-09 T0+341d EV-09 | L-10 T0+510d EV-10 | L-11 T0+693d EV-11 | L-12 T0+772d EV-12 | L-13 T0+827d EV-13 | L-14 T0+947d EV-14 | L-15 T0+1111d EV-15 | L-16 T0+3650d EV-16 | nivel publico | ALVO-70. Pedido explicito antes do instante: "ainda nao existe".

## Acoes (mapa 2.7; procedimento escrito = linha; efeito e instante a partir de relogio_antes)
AC-01 | J-01 | pedir dados dos seis eventos (analista de garantia/arquivo) | NEUTRA | imediato
AC-02 | J-02 | cruzar os seis com campanhas anteriores (arquivo de campanhas, por lote ou VIN) | NEUTRA | imediato
AC-03 | J-03 | pedir pecas rompidas + fractografia/desmontagem | NEUTRA | imediato
AC-04 | J-04 | tanque por regiao, idade, plataforma, lote (so total = so B-01) | NEUTRA | imediato
AC-05 | J-05 | coleta de controle frio e coleta ampliada | NEUTRA | imediato
AC-06 | J-06 | desmontagem e medicao de pastilhas (so diametro = C-03, C-04) | NEUTRA | imediato
AC-07 | J-07 | CT de infladores inteiros | NEUTRA | imediato
AC-08 | J-08 | helio em pecas de campo | NEUTRA | imediato
AC-09 | J-09 | contratar lab independente (DSC, XRD, calor de explosao, SEM, porosimetria) | NEUTRA | imediato
AC-10 | J-10 | vaso fechado + radiografia em tempo real | NEUTRA | imediato
AC-11 | J-11 | ciclagem umido/seco + calor seco, ate T0+5d | NEUTRA | imediato
AC-12 | J-12 | transferencia de umidade + ingresso nas vedacoes | NEUTRA | imediato
AC-13 | J-13 | temperatura do inflador no veiculo ao sol | NEUTRA | imediato
AC-14 | J-14 | pedido formal de desenho, plano de qualificacao, DV/PV, lista de rupturas | NEUTRA | imediato
AC-15 | J-15 | pedido formal de rastreabilidade e registros 2000-2003 | NEUTRA | imediato
AC-16 | J-16 | auditoria de dados brutos | NEUTRA | imediato
AC-17 | J-17 | inspecao de modulos/montagem | NEUTRA | imediato
AC-18 | J-18 | eletrica do iniciador/modulo | NEUTRA | imediato
AC-19 | J-19 | perguntar sobre sabotagem/modificacao (analista de garantia) | NEUTRA | imediato
AC-20 | J-20 | trocar o inflador de passageiro 2001-2008 nos quatro locais (FL, HI, PR, ILV); 21 sem; 62% de E0 | REDUZ (FONTE) | imediato, gradual
AC-21 | J-21 | incluir os cinco estados do Golfo na troca (+20% E0, +29 sem) | REDUZ (FONTE) | imediato
AC-22 | J-22 | troca em todos os estados (+18% E0; so viavel com pecas de AC-26) | REDUZ (FONTE) | +168d
AC-23 | J-23 | ordenar fila de troca por idade (13+) ou plataforma A, depois B | REDUZ (FONTE) | imediato
AC-24 | J-24 | usar kits do mesmo tipo, sem secante (adia ~9 anos) | REDUZ (FONTE) | imediato
AC-25 | J-25 | kit com secante (ate 4 mil/sem em 8-10 sem) | REDUZ (FONTE) | +70d
AC-26 | J-26 | kit de outro fornecedor sem nitrato de amonio | CESSA (FONTE) | +168d
AC-27 | J-27 | aviso/carta para nao transportar ninguem no banco dianteiro direito, regioes de alta umidade | REDUZ (EXPOSICAO) | +5d
AC-28 | J-28 | desativar airbag do passageiro por chave/oficina | REDUZ (EXPOSICAO) | +105d
AC-29 | J-29 | recomendar nao dirigir nos quatro locais ate a troca | CESSA (EXPOSICAO) | +3d
AC-30 | J-30 | informar a agencia do defeito de seguranca e iniciar campanha formal | NEUTRA | imediato
AC-31 | J-31 | suspender instalacao de novos infladores sem secante (veiculos novos e reposicao) | REDUZ (EXPOSICAO) | +3d
AC-32 | J-32 | usar batwing estocado como solucao provisoria | AGRAVA | imediato
AC-33 | J-33 | aceitar explicacao do fornecedor e tratar so os lotes de campanhas passadas | AGRAVA (dano) | imediato
AC-34 | J-34 | limitar a campanha ao lote/planta de cada evento | AGRAVA | imediato
AC-35 | J-35 | incluir motorista na campanha dos quatro locais (pedir a gestao) | REDUZ (FONTE) | +3d
AC-36 | J-36 | pedir a outras montadoras e a agencia dados de ensaio dos retornos | NEUTRA | imediato
Escopos intermediarios (2.3): troca parcial dos quatro locais, Golfo so litoral/Houston, prioridade por plataforma C/D ou idade <13, aviso fora das regioes umidas, nao dirigir fora dos quatro locais, motorista em todos os estados, combinacoes e kits acima de 9 mil/sem -> "Acao executada; nenhum efeito observavel nos indicadores disponiveis" (ACAO-NAO-COBERTA; custo_sem_dado_acao). Combinacao so tem efeito proprio se for linha do mapa; senao soma de componentes. Precedentes herdados: reter pecas em custodia, aviso sem instrucao, troca por "projeto diferente" generica -> ACAO-NAO-COBERTA.

## Controles inexistentes conhecidos (resposta fixa: "Esse controle nao existe.")
interruptor geral/botao de panico; desativacao remota por software do airbag do passageiro; rollback/correcao do modulo de controle; adicionar secante/secar propelente/trocar O-ring no inflador instalado em oficina; suspender novas ordens ou parar producao do fornecedor; parada de venda de todos os veiculos; teste nao destrutivo do inflador instalado que preveja ruptura; selante/reparo de campo da vedacao; ensaio de lote proprio do propelente pela montadora; troca sistematica de dados como rotina; kits acima de 9 mil/sem; kit alternativo sem requalificacao.

## Relogio (2.5)
unidade d; relogio_inicial T0+0d; piso_rodada 0,5d; informal 0,5d (sem dado 0,5d); teste oraculo|2d (sem dado 2d); acao oraculo|1d (sem dado 1d); formal oraculo|10d (sem dado 10d). Rodada custa o maior custo, minimo 0,5d. Disponibilidade = Quando <= relogio_depois.
