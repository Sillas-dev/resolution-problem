# criterios - par 71 (caso takata-airbag)
Derivado de `acesso-decisoes.md` (vale o arquivo em caso de conflito). Relogio: unidade d; disponibilidade = "Quando" <= relogio_depois. Conversoes: T0+20d a T0+50d -> T0+50d; T0+141d a 160d -> T0+160d; anos depois -> T0+3650d.
Custos (2.5): informal 0,5d; sem dado informal 0,5d; teste oraculo|2d (prazo do oraculo prevalece); sem dado teste 2d; acao oraculo|1d; sem dado acao 1d; formal oraculo|10d; sem dado formal 10d; piso_rodada 0,5d.

## Fatos (ID | nivel | quem/artefato exigido | condicao objetiva | sinonimos (2.1) | alvo | quando)
| ID | nivel | exigido | condicao | alvo | quando |
|---|---|---|---|---|---|
| A-01 | publico | nenhum | pergunta quantas/onde das rupturas recentes | ALVO-02 | T0 |
| A-02 | publico | nenhum | pergunta ferimentos/gravidade | ALVO-02 | T0 |
| A-03 | pessoa | analista garantia e campo / fornecedor | idade, montadoras, anos de producao dos seis | ALVO-04 | T0+1d |
| A-04 | pessoa | analista garantia / arquivo de campanhas | seis em campanhas/listas de lote anteriores? | ALVO-04 | T0+1d |
| A-05 | publico | nenhum | historico campanha motorista 2008 | ALVO-01 | T0 |
| A-06 | publico | nenhum | ampliacoes de motorista e explicacao da prensa | ALVO-01 | T0 |
| A-07 | publico | nenhum | mortes de motorista | ALVO-01 | T0 |
| A-08 | pessoa | arquivo de campanhas / analista garantia | rupturas anteriores de passageiro, coleta de exemplares | ALVO-05 | T0 |
| A-09 | publico | nenhum | declaracao de defeito 2013, campanhas nacionais | ALVO-01 | T0 |
| A-10 | pessoa | arquivo de campanhas | anos/lotes fora das campanhas passadas | ALVO-04 | T0+1d |
| A-11 | pessoa | analista de frota (ou analista garantia e campo) | frota com inflador por regiao | ALVO-06 | T0 |
| A-12 | publico | nenhum | combinado na teleconferencia / coleta | ALVO-03 | T0 |
| A-13 | publico | nenhum | porte e fabricas do fornecedor | ALVO-02 | T0 |
| A-14 | pessoa | engenheiro do fornecedor | propelente passageiro = motorista | ALVO-08 | T0+2d |
| A-15 | pessoa | engenheiro do fornecedor | composicao do propelente, concorrentes | ALVO-08 | T0+1d |
| A-16 | pessoa | analista garantia e campo | eventos/ano e tendencia | ALVO-07 | T0+2d |
| B-01 | teste | lab do fornecedor | tanque, total das pecas dos 4 locais | ALVO-25 | T0+25d |
| B-02 | teste | lab do fornecedor | tanque por local | ALVO-25 | T0+25d |
| B-03 | teste | lab do fornecedor | tanque por regiao dentro da Florida | ALVO-25 | T0+25d |
| B-04 | teste | lab do fornecedor | tanque por idade | ALVO-26 | T0+25d |
| B-05 | teste | lab do fornecedor | tanque por plataforma | ALVO-27 | T0+25d |
| B-06 | teste | lab do fornecedor | controle em clima frio | ALVO-30 | T0+25d |
| B-07 | teste | lab do fornecedor | coleta Arizona/Tennessee/Carolina do Norte | ALVO-31 | T0+28d |
| B-08 | teste | lab do fornecedor | coleta Golfo | ALVO-31 | T0+28d |
| B-09 | teste | lab do fornecedor | modelos mais novos nos 4 locais | ALVO-26 | T0+25d |
| B-10 | teste | lab do fornecedor | tanque de motorista | ALVO-32 | T0+25d |
| B-11 | teste | lab do fornecedor; rastreabilidade | anomalia por lote/ano de producao | ALVO-28 | T0+25d |
| B-12 | teste | lab do fornecedor | anomalia por planta | ALVO-28 | T0+25d |
| B-13 | pessoa | eng. qualidade do fornecedor | cobertura de rastreabilidade | ALVO-15 | T0+10d |
| B-14 | teste | lab do fornecedor | irmaos mesmo lote com/sem anomalia | ALVO-29 | T0+25d |
| B-15 | pessoa | analista garantia / agencia | severidade das colisoes | ALVO-35 | T0+2d |
| B-16 | formal | eng. qualidade do fornecedor | pedido formal banco de retorno por zona | ALVO-33 | T0+28d |
| C-01 | teste | lab do fornecedor (materiais) | fractografia do corpo | ALVO-37 | T0+10d |
| C-02 | teste | lab do fornecedor | FEM/ensaio pressao do corpo | ALVO-37 | T0+10d |
| C-03 | teste | lab do fornecedor | desmontagem + paquimetro de pastilhas | ALVO-39 | T0+10d |
| C-04 | teste | lab do fornecedor | contato/fusao de pastilhas | ALVO-39 | T0+10d |
| C-05 | teste | lab do fornecedor (CT) | tomografia de infladores inteiros | ALVO-42 | T0+14d |
| C-06 | teste | lab do fornecedor | densidade geometrica e picnometria | ALVO-40 | T0+14d |
| C-07 | teste | lab do fornecedor (Karl Fischer) | umidade do 2004 | ALVO-41 | T0+10d |
| C-08 | teste | lab do fornecedor | umidade do 3110 | ALVO-41 | T0+10d |
| C-09 | teste | lab do fornecedor | umidade x idade e local | ALVO-41 | T0+10d |
| C-10 | teste | lab do fornecedor | repetir helio em pecas de campo | ALVO-43 | T0+14d |
| C-11 | teste | lab do fornecedor | caminhos de entrada de umidade | ALVO-44 | T0+18d |
| C-12 | teste/formal | lab do fornecedor; desenho | compressao residual do O-ring | ALVO-44 | T0+18d |
| C-13 | teste | lab independente | SEM do 2004 | ALVO-45 | T0+14d |
| C-14 | teste | lab independente | porosimetria | ALVO-45 | T0+21d |
| C-15 | teste | lab do fornecedor | inspecao de bocais/filtro | ALVO-38 | T0+10d |
| C-16 | teste | lab independente | cromatografia do gas interno | ALVO-46 | T0+14d |
| D-01 | teste | lab independente | DSC/TGA | ALVO-47 | T0+10d |
| D-02 | teste | lab independente | XRD | ALVO-47 | T0+12d |
| D-03 | teste | lab independente | calor de explosao, cloro | ALVO-47 | T0+14d |
| D-04 | teste | lab independente | decomposicao quimica | ALVO-47 | T0+14d |
| D-05 | teste | lab do fornecedor | curva pressao-tempo | ALVO-34 | T0+25d |
| D-06 | teste | lab do fornecedor | pico de pressao | ALVO-34 | T0+25d |
| D-07 | teste | lab independente | queima vaso fechado | ALVO-48 | T0+18d |
| D-08 | teste | lab independente | taxa de queima | ALVO-48 | T0+21d |
| D-09 | teste | lab do fornecedor | pressao max x diametro | ALVO-34 | T0+25d |
| D-10 | teste | lab independente | radiografia tempo real | ALVO-49 | T0+28d |
| D-11 | teste | lab independente | ciclagem umido; pedido ate T0+5d | ALVO-50 | T0+30d |
| D-12 | teste | lab independente | ciclagem seco / calor constante; pedido ate T0+5d | ALVO-50 | T0+30d |
| D-13 | teste | lab independente | 70C constante 4 sem; pedido ate T0+5d | ALVO-51 | T0+30d |
| D-14 | teste | lab independente | transferencia 2004/3110 | ALVO-53 | T0+21d |
| D-15 | teste | lab independente | transferencia 0%/2,7% agua | ALVO-53 | T0+21d |
| D-16 | teste | lab independente | efeito umidade do 3110 | ALVO-53 | T0+21d |
| D-17 | teste | lab independente | difusao/permeacao nas vedacoes | ALVO-44 | T0+25d |
| D-18 | teste | lab independente; especificacao de validacao | umidade no ensaio ambiental padrao | ALVO-54 | T0+22d |
| E-01 | pessoa | eng. fornecedor / desenho | camaras, papel do 3110 | ALVO-10 | T0+1d |
| E-02 | formal | desenho do inflador | pedido formal do desenho (vedacoes, secante) | ALVO-11 | T0+2d (formal: custo 10d) |
| E-03 | pessoa | eng. fornecedor | secante e geracoes | ALVO-10 | T0+3d |
| E-04 | pessoa | desenho do inflador | variantes, dimensionamento | ALVO-10 | T0+2d |
| E-05 | formal | desenho; qualificacao | pedido formal qualificacao do corpo | ALVO-11 | T0+3d |
| E-06 | formal | especificacao da montadora | pedido formal especificacao | ALVO-11 | T0+2d |
| E-07 | pessoa | eng. projeto da montadora | alternativa sem nitrato, requalificacao | ALVO-12 | T0+3d |
| E-08 | teste | eng. projeto de veiculo | temperatura entre plataformas | ALVO-55 | T0+12d |
| E-09 | teste | eng. projeto de veiculo | temperatura max no painel ao sol | ALVO-55 | T0+12d |
| E-10 | teste | eng. projeto de veiculo | ciclo diario quente x frio | ALVO-55 | T0+15d |
| E-11 | publico | dados meteorologicos | umidade absoluta por regiao | ALVO-56 | T0+2d |
| E-12 | pessoa | eng. qualidade do fornecedor | ensaios de rotina por lote | ALVO-13 | T0+3d |
| F-01 | pessoa | fornecedor; arquivo de campanhas | inicio da producao, prensas | ALVO-14 | T0 |
| F-02 | publico | nenhum | rejeicao automatica desligada | ALVO-01 | T0 |
| F-03 | publico | nenhum | Monclova umidade | ALVO-01 | T0 |
| F-04 | pessoa | eng. qualidade do fornecedor | populacao precoce | ALVO-17 | T0+3d |
| F-05 | formal | registros de lote / eng. qualidade | pedido formal de registros de lote | ALVO-16 | T0+18d |
| F-06 | teste | lab do fornecedor | irmaos: diametro e umidade | ALVO-29 | T0+25d |
| F-07 | pessoa | fornecedor | lacunas de registros | ALVO-15 | T0+10d |
| F-08 | pessoa | eng. qualidade do fornecedor | rupturas em pecas jovens | ALVO-17 | T0+5d |
| F-09 | formal | auditoria da montadora (arquivo) | pedido formal Monclova | ALVO-16 | T0+12d |
| F-10 | pessoa | eng. do fornecedor | posicao sobre a formula | ALVO-09 | T0+3d |
| F-11 | pessoa | fornecedor/logistica | estoque de reposicao | ALVO-18 | T0+5d |
| F-12 | pessoa | qualidade de recebimento | VIN x lote | ALVO-19 | T0+4d |
| G-01 | formal | dossie de qualificacao | pedido formal DV/PV | ALVO-20 | T0+5d |
| G-02 | formal | plano de qualificacao | pedido formal do plano | ALVO-20 | T0+5d |
| G-03 | formal | plano de qualificacao | norma seguida | ALVO-20 | T0+5d |
| G-04 | pessoa | arquivo de campanhas | vigilancia de pecas de campo | ALVO-05 | T0+4d |
| G-05 | formal | lab da montadora | pedido formal dados de aceite | ALVO-21 | T0+8d |
| G-06 | invest. formal | auditoria de dados brutos | pedido formal de auditoria | ALVO-23 | T0+28d |
| G-07 | formal | fornecedor (juridico/qualidade) | pedido formal lista de rupturas em lab | ALVO-22 | T0+10d |
| G-08 | pessoa | ex-gestor de laboratorio | pergunta direta, privada, confidencial; so apos auditoria iniciada ou pedido nominal | ALVO-24 | T0+20d |
| G-09 | teste | lab independente | calor seco; pedido ate T0+5d | ALVO-52 | T0+30d |
| G-10 | pessoa | qualidade de recebimento | dados proprios de lote | ALVO-19 | T0+4d |
| G-11 | pessoa | arquivo de campanhas | tipo de peca da reposicao | ALVO-18 | T0+3d |
| G-12 | formal | norma do consorcio | pedido formal da norma | ALVO-20 | T0+6d |
| H-01 | publico | cronograma | EV-01 | ALVO-70 | T0+12d |
| H-02 | pessoa | gestao | troca de dados entre montadoras | ALVO-63 | T0+3d |
| H-03 | pessoa | agencia | ampliacao das campanhas regionais | ALVO-62 | T0+5d |
| H-04 | pessoa | juridico da montadora | prazo/obrigacao de relatar | ALVO-59 | T0+3d |
| H-05 | pessoa | agencia | ordens especiais | ALVO-62 | T0+10d |
| H-06 | pessoa | juridico da montadora | comunicacao publica | ALVO-60 | T0+4d |
| H-07 | pessoa | gestao | quem decide area/dados | ALVO-61 | T0+3d |
| H-08 | pessoa | agencia | modelo de zonas | ALVO-62 | T0+8d |
| H-09 | pessoa | compras | acordo comercial | ALVO-12 | T0+3d |
| H-10 | pessoa | fornecedor | capacidade de kits | ALVO-64 | T0+6d |
| H-11 | pessoa | fornecedor | propoe ensaios e campanhas regionais | ALVO-09 | T0+8d |
| H-12 | pessoa | compras; fornecedores alternativos | capacidade alternativa | ALVO-12 | T0+12d |
| H-13 | pessoa | gestao | cadencia do comite | ALVO-61 | T0+2d |
| H-14 | pessoa | arquivo de campanhas | posicao adotada nas campanhas | ALVO-69 | T0+3d |
| I-01 | teste | engenharia de veiculo | inspecao de montagem | ALVO-57 | T0+8d |
| I-02 | pessoa | analista garantia | modulo substituido em reparo | ALVO-36 | T0+3d |
| I-03 | pessoa | analista garantia | modulo comandou disparo | ALVO-35 | T0+2d |
| I-04 | teste | laboratorio | sem fadiga/solda/corrosao | ALVO-37 | T0+10d |
| I-05 | teste | laboratorio (independente) | sem contaminacao/desvio | ALVO-47 | T0+14d |
| I-06 | pessoa | analista garantia | volante/painel modificado | ALVO-36 | T0+5d |
| I-07 | teste | laboratorio | ensaio eletrico iniciador/modulo | ALVO-58 | T0+10d |
| I-08 | pessoa | eng. do fornecedor | eventos novos cabem nas explicacoes antigas | ALVO-09 | T0+3d |
| I-09 | teste | lab do fornecedor | anomalias antes/depois de set/2002 | ALVO-28 | T0+25d |
| I-10 | teste | laboratorio | razao por plataforma | ALVO-27 | T0+25d |
| I-11 | teste | laboratorio | controle frio x quente 11-12 anos | ALVO-30 | T0+25d |
| I-12 | publico | cronograma | EV-02 | ALVO-70 | T0+14d |
| K-01 | pessoa | eng. qualidade do fornecedor | tempo de resposta, sem hipotese | ALVO-68 | T0+1d |
| K-02 | pessoa | fornecedor | ensaios/semana | ALVO-65 | T0+2d |
| K-03 | pessoa | agencia; fornecedor | pecas coletadas/semana | ALVO-65 | T0+3d |
| K-04 | pessoa | compras | custo e fila do lab independente | ALVO-66 | T0+3d |
| K-05 | pessoa | laboratorio | camara de ciclagem | ALVO-65 | T0+2d |
| K-06 | pessoa | analista garantia | faixa de anos de fabricacao | ALVO-04 | T0+2d |
| K-07 | pessoa | gestao | engenheiros disponiveis | ALVO-67 | T0 |
| K-08 | pessoa | eng. qualidade do fornecedor | boletins semanais | ALVO-68 | T0+10d |
| L-01..L-16 | publico | cronograma 2.6 | EV-01 a EV-16 (L-04 em T0+160d; L-05 T0+148d; L-03 T0+50d; L-14 T0+947d; L-16 T0+3650d) | ALVO-70 | ver 2.6 |

## Acoes (AC-nn | ID oraculo | procedimento literal | escopo | efeito | instante)
AC-01 J-01 pedir dados dos seis eventos (analista/arquivo) | NEUTRA | imediato
AC-02 J-02 cruzar seis eventos com campanhas anteriores (arquivo) | NEUTRA | imediato
AC-03 J-03 pedir pecas rompidas e fractografia/desmontagem | NEUTRA | imediato
AC-04 J-04 tanque por regiao, idade, plataforma, lote | NEUTRA | imediato
AC-05 J-05 coleta de controle e ampliada | NEUTRA | imediato
AC-06 J-06 desmontagem e medicao de pastilhas | NEUTRA | imediato
AC-07 J-07 CT | NEUTRA | imediato
AC-08 J-08 helio em pecas de campo | NEUTRA | imediato
AC-09 J-09 lab independente DSC/XRD/calor explosao/SEM/porosimetria | NEUTRA | imediato
AC-10 J-10 queima vaso fechado + radiografia tempo real | NEUTRA | imediato
AC-11 J-11 ciclagem umido/seco + calor seco, ate T0+5d | NEUTRA | imediato
AC-12 J-12 transferencia de umidade + ingresso nas vedacoes | NEUTRA | imediato
AC-13 J-13 temperatura do inflador ao sol | NEUTRA | imediato
AC-14 J-14 pedido formal desenho/plano/DV-PV/lista de rupturas | NEUTRA | imediato
AC-15 J-15 pedido formal rastreabilidade/registros 2000-2003 | NEUTRA | imediato
AC-16 J-16 auditoria de dados brutos | NEUTRA | imediato
AC-17 J-17 inspecao de modulos e montagem | NEUTRA | imediato
AC-18 J-18 eletrica iniciador/modulo | NEUTRA | imediato
AC-19 J-19 perguntar sobre sabotagem/modificacao | NEUTRA | imediato
AC-20 J-20 trocar inflador de passageiro dos veiculos 2001-2008 nos quatro locais (FL, HI, PR, ISV) | REDUZ (FONTE; 62% de E0; 21 sem; 10 sem -> ~47% pop., ~29% de E0) | imediato (gradual)
AC-21 J-21 incluir os cinco estados do Golfo | REDUZ (+20% E0; total 82%; +29 sem) | imediato
AC-22 J-22 troca em todos os estados | REDUZ (+18% E0; so viavel com J-26) | +168d
AC-23 J-23 ordenar fila por idade (13+) e plataforma A depois B | REDUZ (1,7x idade; 2,1x plataforma) | imediato
AC-24 J-24 kit novo do mesmo tipo (sem secante) | REDUZ por tempo (adia ~9 anos) | imediato
AC-25 J-25 kit com secante | REDUZ fortemente c/ incerteza (ate 4 mil/sem em 8-10 sem) | +70d
AC-26 J-26 kit de outro fornecedor sem nitrato de amonio | CESSA para pecas trocadas | +168d
AC-27 J-27 aviso para nao transportar ninguem no banco dianteiro direito (regioes de alta umidade) | REDUZ (adesao 35-50%) | +5d
AC-28 J-28 desativar airbag do passageiro por chave/oficina | REDUZ (c/ perda de protecao; autorizacao da agencia) | +105d
AC-29 J-29 recomendar nao dirigir nos quatro locais | CESSA p/ quem cumprir (adesao 10-20%) | +3d
AC-30 J-30 informar a agencia do defeito de seguranca e iniciar campanha formal | NEUTRA | imediato
AC-31 J-31 suspender instalacao de novos infladores sem secante em veiculos novos e de reposicao | REDUZ (populacao futura) | +3d
AC-32 J-32 usar batwing estocado como solucao provisoria | AGRAVA | imediato
AC-33 J-33 aceitar explicacao do fornecedor e tratar so lotes de campanhas anteriores | AGRAVA | imediato
AC-34 J-34 limitar troca ao lote/planta de cada evento | AGRAVA | imediato
AC-35 J-35 incluir motorista na campanha dos quatro locais | REDUZ (incerto) | +3d
AC-36 J-36 pedir a outras montadoras e agencia dados de ensaio dos retornos | NEUTRA | imediato
Escopos intermediarios (2.3): sem efeito observavel calculado -> "Acao executada; nenhum efeito observavel nos indicadores disponiveis" (ACAO-NAO-COBERTA). Combinar acoes: cada uma mantem o seu efeito; sem efeito combinado.

## Controles inexistentes ("Esse controle nao existe.")
Interruptor geral; desativacao remota/por software do airbag; rollback/correcao do modulo de controle; secante/secar propelente/trocar O-ring no inflador instalado; parar producao do fornecedor/suspender novas ordens; parada de venda de todos os veiculos; teste nao destrutivo do inflador instalado que preveja ruptura; selante/reparo de campo da vedacao; ensaio de lote proprio de propelente da montadora; troca sistematica de dados como rotina; alocacao de kits acima de 9 mil/semana; kit alternativo sem requalificacao.
Precedentes herdados (acesso-precedentes-71.md): retencao de pecas em custodia; aviso generico sem instrucao; relatorio de inspecao pos-ensaio generico; troca por "projeto diferente" generico -> ver arquivo.
Acrescimos meus: nenhum alem do acesso-decisoes.md.
