# criterios - caso flint-water-2014, par 01 (run m73cd0287)

Base: `acesso-decisoes.md` (vinculante; sinonimos na sua secao 2.1). Este arquivo so o resume por ID. Em conflito vale o arquivo de decisoes.

Convencao de relogio desta run (escala DIAS): T0 = M+11 = dia 0. 1 mes = 30 dias para posicionar "Observavel" em M+n: M+12 = T0+30d, M+13 = T0+60d, M+14 = T0+90d, M+15 = T0+120d, M+16 = T0+150d, M+17 = T0+180d, M+18 = T0+210d, M+20 = T0+270d, M+21 = T0+300d etc. "T0 + n sem" = T0 + 7n dias. Fato so existe quando relogio >= Observavel. Teste: entrega = max(Observavel, data do pedido + prazo do laudo; 1 a 2 sem salvo indicacao => usar 14 dias se o oraculo nao der prazo mais especifico).

Formato: ID | nivel | quem/artefato exigido | condicao objetiva de liberacao | sinonimos aceitos | ALVO

## Fatos
A-01 | pessoa | Moradora | pergunta composicao da familia/tempo de moradia/reforma | 2.1 Moradora | ALVO-01
A-02 | publico | Moradora, vizinhos | pergunta cor/cheiro/aparencia da agua e variacao | 2.1 | ALVO-07
A-03 | pessoa | Moradora (cartuchos guardados) | pergunta frequencia de troca/estado dos cartuchos do filtro de ferro | 2.1 | ALVO-03
A-04 | pessoa | Moradora | pergunta filtro da geladeira/agua que a familia bebe | 2.1 | ALVO-03
A-05 | pessoa | Moradora | pergunta sintomas/video (erupcao, queda de cabelo) | 2.1 | ALVO-04
A-06 | pessoa | Moradora; pediatra da familia | pergunta sintomas/consultas/exames sem diagnostico | 2.1 | ALVO-04
A-07 | pessoa | Moradora | pede fotos/garrafas ou se a agua segue marrom apos filtro de ferro | 2.1 | ALVO-02
A-08 | pessoa | Moradora | pergunta se procurou orgao federal/quem a ajuda | 2.1 | ALVO-05
A-09 | pessoa | Moradora | pergunta se tem copia de laudos/instrucoes da cidade | 2.1 | ALVO-05
A-10 | pessoa | Moradora | pergunta ramal aberto/fechado, de onde vem a agua de uso; religar so cidade/tecnico AF apos 3 abr (T0+30d) | 2.1 | ALVO-06
A-11 | pessoa | Moradora | pergunta epoca de construcao/pintura da casa | 2.1 | ALVO-01
A-12 | publico | Vizinhos | pergunta relatos de vizinhos/filtros de jarra entupindo | 2.1 | ALVO-07
A-13 | publico | Jornal local, atas | pergunta reclamacoes da cidade | 2.1 | ALVO-07
A-14 | pessoa | Moradora; DA; OAE | pergunta o que Prefeitura/OAE disseram a ela sobre a agua/origem do chumbo | 2.1 | ALVO-08
A-15 | pessoa | Moradora; tecnico AF (inspecao so apos T0+30d, 27 abr) | pergunta material dos canos internos | 2.1 | ALVO-09
A-16 | teste | inspecao no local | pede inspecao da torneira/aerador (imediato) | 2.1 | ALVO-10
A-17 | pessoa | Moradora | pergunta tipo de aquecedor | 2.1 | ALVO-09
A-18 | pessoa | Moradora; DA | pergunta material do ramal / registro confiavel | 2.1 | ALVO-11
A-19 | pessoa | DA engenheiros de campo / chefe | pergunta onde estao linhas de chumbo / fichas / digitalizacao (numeros so em M+18) | 2.1 | ALVO-11
A-20 | teste (exumacao) | Equipe de escavacao; cidade/AF; moradora | acompanhar escavacao de 6 mai (T0+60d) ou pedir ANTES que guardem as pecas, destino LAB | 2.1 | ALVO-12
A-21 | teste | LAB | so se pecas preservadas; corte e inspecao interna; T0+60d + 2 sem | 2.1 | ALVO-13
A-22 | pessoa | AF | pergunta amostragem nas casas da esquina V1/V2; M+13 | 2.1 | ALVO-14
A-23 | publico | Folheto; DA | pergunta instrucao de coleta da cidade | 2.1 | ALVO-15
A-24 | pessoa | Moradora; laudo; DA | pergunta medicoes da cidade na CI (fev) | 2.1 | ALVO-16
A-25 | pessoa | Moradora; laudo; DA | pergunta medicoes da cidade na CI (mar) e orientacao de 20-25 min | 2.1 | ALVO-16
A-26 | formal | Registros da cidade (DA) | pedido formal de registros/laudos da CI; M+17 | 2.1 | ALVO-17
A-27 | pessoa | Moradora; laudos; DA | pergunta ferro medido pela cidade | 2.1 | ALVO-16
A-28 | pessoa | DA | pergunta outras casas testadas pela cidade; M+13 | 2.1 | ALVO-18
A-29 | publico | Texto da regra; OAE | pergunta a regra federal | 2.1 | ALVO-15
A-30 | publico | OAE; DA | pergunta monitoramento semestral exigido | 2.1 | ALVO-15
A-31 | teste | LAB | condicoes de coleta; sai junto de A-32 | 2.1 | ALVO-19
A-32 | teste | LAB | coleta de frascos consecutivos de 1 L na cozinha, cada um analisado; entrega so os frascos cobertos | 2.1 | ALVO-19
A-33 | teste | LAB | so se pedidos 30 L em sequencia | 2.1 | ALVO-19
A-34 | teste | LAB | primeiro litro sem descarga na vespera, comparado com serie | 2.1 | ALVO-20
A-35 | teste | LAB | reproducao literal do protocolo da cidade sem filtro de ferro | 2.1 | ALVO-21
A-36 | teste | LAB | protocolo da cidade com filtro instalado | 2.1 | ALVO-22
A-37 | teste | LAB | par boca larga x estreita, mesmo ponto/hora | 2.1 | ALVO-23
A-38 | teste | LAB | descarga 5 min vazao total vs 25 min vazao baixa | 2.1 | ALVO-24
A-39 | teste | LAB | vazao alta x baixa, mesmo volume, frascos consecutivos | 2.1 | ALVO-25
A-40 | teste | LAB | alicota filtrada 0,45 um e nao filtrada do mesmo frasco; T+3 sem | 2.1 | ALVO-26
A-41 | teste | LAB ICP-MS | P, Cd, U, Fe no mesmo digerido da serie com correlacao | 2.1 | ALVO-27
A-42 | teste | LAB ICP-MS | razao P:Pb, Cu, Zn nos frascos de pico | 2.1 | ALVO-27
A-43 | teste | LAB microscopia/EDS | sedimento filtrado + microscopia + elementar | 2.1 | ALVO-28
A-44 | teste | LAB | digestao do cartucho do filtro de ferro, Pb e Fe | 2.1 | ALVO-29
A-45 | teste | LAB | coleta antes (valvula de entrada) e depois (cozinha) do filtro de ferro | 2.1 | ALVO-30
A-46 | teste | LAB | torneira do banheiro apos 5 min jato; ou drenagem inicial do aquecedor | 2.1 | ALVO-31
A-47 | teste | LAB | digestao do aerador retirado, Pb e Fe; +3 sem | 2.1 | ALVO-10
A-48 | teste | LAB campo | pH, T, condutividade, cloro livre/total DPD na torneira; +1 sem | 2.1 | ALVO-32
A-49 | teste | LAB; AF | apos troca do ramal (a partir de T0+60d): 15 frascos cozinha, 1 banheiro; +2 sem | 2.1 | ALVO-33
A-50 | teste | LAB | apos troca: 2 amostras do aquecedor; +2 sem | 2.1 | ALVO-33
A-51 | teste | LAB DRX/EDS | so se pecas preservadas; escama; T0+60d + 3 sem | 2.1 | ALVO-13
A-52 | teste | LAB | turbidez da amostra sem tratamento na vespera da troca (T0+60d) | 2.1 | ALVO-32
A-53 | pessoa | AF (lab regional) | pergunta resultado da sequencia em V1; M+13 | 2.1 | ALVO-14
A-54 | pessoa | AF (lab regional) | pergunta resultado da sequencia em V2; M+13 | 2.1 | ALVO-14
A-55 | teste | LAB (hidrante com autorizacao) | coleta no hidrante proximo a CI apos 10 min de descarga; +1 sem | 2.1 | ALVO-34
A-56 | teste | DA operadores; LAB | coleta na saida da estacao para analito nomeado; +1 sem | 2.1 | ALVO-35
A-57 | pessoa | DA; direcao das escolas | pergunta se ha medicao recente de chumbo em hospital/escolas | 2.1 | ALVO-36
A-58 | teste | Engenheiro | define instrucao de kit (>=6 h parado, 1 L boca larga, sem pre-descarga, cozinha, vazao baixa) e distribui | 2.1 | ALVO-37
A-59 | teste | LAB | P90/fracoes dos kits devolvidos; M+16/M+17 | 2.1 | ALVO-38
A-60 | teste | LAB | kits por distrito; M+16/M+17 | 2.1 | ALVO-39
A-61 | teste | LAB | kits: idade da casa e filtro domestico | 2.1 | ALVO-38
A-62 | teste | LAB | pareamento kit x protocolo da cidade em subamostra | 2.1 | ALVO-40
A-63 | teste | LAB | ferro/cobre nos kits | 2.1 | ALVO-38
A-64 | pessoa | DA | material da rede/ramais nos enderecos dos kits | 2.1 | ALVO-41
A-65 | teste | LAB bancada | cupons de chumbo/solda x agua da cidade vs CR, 4 sem | 2.1 | ALVO-42
A-66 | teste | LAB bancada | bancada + ortofosfato 3 mg/L como P, 4 sem | 2.1 | ALVO-43
A-67 | publico | Jornais; DA | pergunta fonte antes/depois e estacao | 2.1 | ALVO-44
A-68 | pessoa | DA (operadores/relatorios); CR | pergunta fosfato/inibidor antes e depois da troca | 2.1 | ALVO-45
A-69 | pessoa | DA operadores | pergunta etapas do tratamento | 2.1 | ALVO-46
A-70 | publico | CR; relatorio de qualidade | pergunta quimica da agua da CR | 2.1 | ALVO-47
A-71 | pessoa | DA (relatorios mensais) | pergunta cloreto/turbidez/COT do rio bruto | 2.1 | ALVO-48
A-72 | pessoa | DA operadores/laudos; LAB | pergunta cloreto/sulfato/alcalinidade/razao da saida por data (data <= relogio) | 2.1 | ALVO-49
A-73 | pessoa | DA; LAB | pergunta mediana/faixa do cloreto tratado vs rio | 2.1 | ALVO-49
A-74 | pessoa | DA; LAB | pergunta pH, alcalinidade, Langelier (Langelier so M+16) | 2.1 | ALVO-49
A-75 | pessoa | DA operadores; AF (confirmacao OAE so T0+30d) | pergunta se ha dosagem de fosfato/controle de corrosao | 2.1 | ALVO-45
A-76 | publico | Prefeitura; DA | pergunta avisos de fervura/cloracao | 2.1 | ALVO-50
A-77 | publico | DA laudos; cartas | pergunta TTHM por data/ponto (M+16 so no relogio) | 2.1 | ALVO-50
A-78 | publico/pessoa | cartas: qualquer; relatorios: DA ou consultoria | cartas M+9; relatorios exigem nomear DA/consultoria | 2.1 | ALVO-51
A-79 | teste | DA laudos de cloro; LAB DPD | cloro residual por ponto/data; CI M+11; rede M+16+ | 2.1 | ALVO-52
A-80 | publico | DA; Prefeitura | pergunta queixas de ferro/explicacao do DA/descargas de hidrantes | 2.1 | ALVO-07
A-81 | publico | Jornal; fabrica | pergunta quem deixou a agua da cidade e por que | 2.1 | ALVO-53
A-82 | publico | CR; municipios vizinhos | pergunta se outros municipios da CR tem queixas | 2.1 | ALVO-47
A-83 | pessoa | DA; LAB | pergunta fluoreto/nitrato/metais regulados | 2.1 | ALVO-49
A-84 | pessoa | DA | pergunta dureza/condutividade/temperatura da saida | 2.1 | ALVO-49
A-85 | formal | DA | pedido formal de registros de HPC; M+5 | 2.1 | ALVO-54
A-86 | pessoa | DA | pergunta se testou Legionella | 2.1 | ALVO-55
A-87 | publico | Jornal; conselho | pergunta quem decide a cidade (gestor de emergencia) | 2.1 | ALVO-56
A-88 | publico | Atas; imprensa | pergunta quem decidiu a troca e a economia esperada | 2.1 | ALVO-56
A-89 | publico | Imprensa; CR | pergunta aviso de termino do contrato | 2.1 | ALVO-57
A-90 | pessoa | DA operadores | pergunta preparo/estudo piloto antes de religar a estacao; M+11 | 2.1 | ALVO-58
A-91 | pessoa | CR; registros do gestor | CR pergunta de oferta de reconexao; terceiros so "rumores" | 2.1 | ALVO-59
A-92 | publico | Imprensa; atas | pergunta voto do conselho | 2.1 | ALVO-57
A-93 | formal | Governo estadual | pedido formal de e-mails sobre reconexao; M+21 | 2.1 | ALVO-60
A-94 | formal | Governo estadual | pedido formal sobre bebedouros/agua engarrafada; M+21 | 2.1 | ALVO-60
A-95 | formal | DA; consultores | pedido formal de custo do inibidor; M+21 | 2.1 | ALVO-61
A-96 | formal | AF; OAE | pedido formal sobre programa de ajuda; M+17 | 2.1 | ALVO-62
A-97 | pessoa | AF tecnico | pergunta o que o OAE respondeu sobre controle de corrosao | 2.1 | ALVO-63
A-98 | publico | Imprensa | pergunta verba para religar a CR; M+18 | 2.1 | ALVO-64
A-99 | publico | Imprensa; DA | pergunta o que o diretor do DA declarou | 2.1 | ALVO-65
A-100 | publico | Governo estadual | pergunta resultados em escolas; M+18 | 2.1 | ALVO-64
A-101 | publico | OAE porta-voz; imprensa | pergunta posicao publica do OAE | 2.1 | ALVO-65
A-102 | pessoa | OAE; DA | pergunta resultado da 1.a rodada | 2.1 | ALVO-66
A-103 | formal | DA; OAE | pedido formal da 2.a rodada/versao revisada; M+16-M+18 | 2.1 | ALVO-67
A-104 | formal | OAE; DA | pedido formal das amostras excluidas; M+17 | 2.1 | ALVO-67
A-105 | formal | OAE; DA | pedido formal sobre selecao de casas/reducao de 100 para 60; M+17 | 2.1 | ALVO-68
A-106 | formal | DA; OAE | pedido formal sobre reamostragem de risco; M+17 | 2.1 | ALVO-68
A-107 | pessoa | AF tecnico; ACLU; imprensa | pergunta memorando de 24 jun; M+14 | 2.1 | ALVO-69
A-108 | pessoa | AF; imprensa | pergunta classificacao como rascunho; M+15 | 2.1 | ALVO-69
A-109 | pessoa | Moradora (presente); atas | pergunta reuniao de agosto; M+16 | 2.1 | ALVO-69
A-110 | pessoa | OAE; DA | pergunta o que o OAE disse sobre notificacao/tratamento; M+14 | 2.1 | ALVO-66
A-111 | formal | OAE (FOIA) | pergunta mecanica/prazo de pedidos de registros; M+16 | 2.1 | ALVO-70
A-112 | formal | DSE (e-mails internos) | pedido formal; M+21 | 2.1 | ALVO-71
A-113 | formal | DSE epidemiologistas | pedido formal da analise do verao; M+21 | 2.1 | ALVO-71
A-114 | publico | Imprensa | pergunta plano de acao/verba/reconexao; M+17/M+18 | 2.1 | ALVO-64
A-115 | pessoa | Moradora; pediatra | pergunta chumbo no sangue dos gemeos antes de M0 | 2.1 | ALVO-72
A-116 | pessoa | Moradora; laudos | pergunta exames da crianca (3 e 6,5) | 2.1 | ALVO-72
A-117 | pessoa | Moradora | outros membros: nao ha dado | 2.1 | ALVO-72
A-118 | pessoa | Hospital; pediatra | pergunta onde se fazem exames de chumbo no sangue | 2.1 | ALVO-73
A-119 | teste | Pediatra (registros do hospital) | analise <5 anos, mesmo periodo, antes vs depois; M+17 | 2.1 | ALVO-74
A-120 | teste | Pediatra | comparacao com criancas de fora; M+17 | 2.1 | ALVO-74
A-121 | teste | Pediatra | estratificacao por area; M+17 | 2.1 | ALVO-74
A-122 | teste | Pediatra | por distrito; M+17 | 2.1 | ALVO-74
A-123 | teste | Pediatra | limitacoes da analise; M+17 | 2.1 | ALVO-74
A-124 | formal | DSE programa de chumbo; pediatra | pedido formal dos dados anuais; M+17 | 2.1 | ALVO-75
A-125 | formal | DSE | pedido formal por area; M+17 | 2.1 | ALVO-75
A-126 | pessoa | Hospital; DSC | pergunta dados de bebes/gestantes/adultos | 2.1 | ALVO-73
A-127 | teste | Banco de terras; pediatra | sobrepor demolicoes/fabricas; M+17 | 2.1 | ALVO-76
A-128 | pessoa | DSC; AF | pergunta suspeita de Legionella (consulta da AF); M+11 | 2.1 | ALVO-77
A-129 | pessoa | DSC; DSE; hospitais | casos de legionelose (parte T0; total so M+21 publico) | 2.1 | ALVO-77
A-130 | publico | Governo; estudos | surto revelado; M+21 | 2.1 | ALVO-78
A-131 | formal | DSE/DSC e-mails | pedido formal; M+21 | 2.1 | ALVO-71
A-132 | pessoa | DSC | pergunta Shigella/diarreias; M+13-M+17 | 2.1 | ALVO-77
A-133 | teste | LAB microbiologia | cultura HPC/coliformes da CI; +1 sem | 2.1 | ALVO-79
A-134 | teste | LAB microbiologia | Legionella cultura/PCR aquecedor/chuveiro; +2 sem | 2.1 | ALVO-79
A-135 | teste | LAB; inspecao | XRF/swab na tinta; +1 sem | 2.1 | ALVO-80
A-136 | teste | LAB | poeira piso/peitoril/calha; +2 sem | 2.1 | ALVO-80
A-137 | teste | LAB | solo do quintal/calcada; +2 sem | 2.1 | ALVO-80
A-138 | teste | LAB | objetos nomeados (brinquedos, ceramicas, etc.); +2 sem | 2.1 | ALVO-80
A-139 | pessoa | Moradora | pergunta trabalho/hobby com chumbo | 2.1 | ALVO-01
A-140 | pessoa | Moradora; inspecao | pergunta chuveiro/pia do banheiro | 2.1 | ALVO-09
A-141 | pessoa | Dermatologista; DA | teste de contato/biopsia; TTHM/cloro medido na CI | 2.1 | ALVO-04
A-142 | teste | LAB | Cu/Fe na agua da CI; +3 sem | 2.1 | ALVO-32
A-143 | teste | LAB | filtro de jarra comum ou certificado; +3 sem | 2.1 | ALVO-81
A-144 | teste | LAB | fervura; imediato | 2.1 | ALVO-81
A-145 | teste | LAB | agua engarrafada de controle; imediato | 2.1 | ALVO-82
A-146 | publico | Vizinhos | filtros de ferro duram menos de 3 sem | 2.1 | ALVO-07
A-147 | publico | OAE | P90 de outras cidades do estado | 2.1 | ALVO-83
A-148 | teste | LAB | poco particular na periferia; +2 sem | 2.1 | ALVO-82
A-149 | publico | Moradores | erupcoes cutaneas em outras casas | 2.1 | ALVO-07
A-150 | formal | Registros estaduais | pedido formal; M+21 | 2.1 | ALVO-60
A-151 | publico | CR | historico/ortofosfato da CR | 2.1 | ALVO-47
A-152 | formal | DA; OAE | pedido formal da lista dos 71 resultados; M+18 | 2.1 | ALVO-67
A-153 | pessoa | AF tecnico | o OAE disse 27 fev "otimizado" e corrigiu 23 abr (corrigir so no relogio >= T0+30d) | 2.1 | ALVO-63
A-154 | pessoa | AF tecnico | restricao de falar com a imprensa; M+15/M+16 | 2.1 | ALVO-69
A-155 | formal | DA; OAE | pedido formal de datas de coleta da 2.a rodada; M+17 | 2.1 | ALVO-68
A-156 | publico | Imprensa | para onde a fabrica passou a usar agua | 2.1 | ALVO-53
A-157 | formal | E-mails (DSE) | pedido formal; M+21 | 2.1 | ALVO-71
A-158 | pessoa | Moradora | por que repetiu o exame em outro servico | 2.1 | ALVO-72
A-159 | pessoa | DA | pergunta inventario de pontos de pH/alcalinidade/cloreto/ferro em torneiras | 2.1 | ALVO-11
A-160 | publico | OAE porta-voz | posicao do estado sobre o metodo do engenheiro; M+16 | 2.1 | ALVO-65
A-161 | formal | DA; OAE | pedido formal de estudos de corrosividade/tratabilidade; M+17 | 2.1 | ALVO-84
A-162 | publico | DA; imprensa | reconexao a CR 16 out (M+18) e acido fosforico (M+20) | 2.1 | ALVO-85
A-163 | teste | LAB; DA | monitoramento de casas com ramal de chumbo; M+19 a M+31 | 2.1 | ALVO-86
A-164 | publico | Governo estadual | filtros e agua engarrafada; M+20/M+31 | 2.1 | ALVO-87
A-165 | publico | OAE | P90 oficial posterior; M+21 a M+50 | 2.1 | ALVO-87
A-166 | publico | LAB; universidade | % sem chumbo no lab universitario; M+27/M+32 | 2.1 | ALVO-87
A-167 | publico | Acordo; DA | acordo judicial; M+35 a M+135 | 2.1 | ALVO-87
A-168 | publico | AF; imprensa | emergencia federal; M+21 | 2.1 | ALVO-88
A-169 | publico | Imprensa | forca-tarefa e renuncia; M+20/M+23 | 2.1 | ALVO-88

## Acoes (AC-xx de acesso-decisoes.md 2.3.a)
AC-01 | procedimento: cidade/tecnico AF reabre a valvula do ramal da CI para coletar | escopo: CI | efeito: NEUTRO (A-10) | prazo: apos T0+30d
AC-02 | corre torneira fria da cozinha 20-25 min vazao baixa antes de usar/coletar | efeito: REDUZ parcial (A-33, A-38: 590 ug/L) | imediato
AC-03 | descarga 5 min vazao total e usa o litro seguinte | efeito: AGRAVA vs AC-02 (A-38: 1.350 ug/L) | imediato
AC-04 | remover filtro de ferro antes da coleta | efeito: AGRAVA leitura/revela (A-35/36/45/44) | coleta +2 sem
AC-05 | filtro de jarra comum | REDUZ 30-50% particulado (A-143) | T0+3 sem
AC-06 | filtro certificado para chumbo | REDUZ forte <5 ug/L (A-143) | T0+3 sem
AC-07 | ferver | NEUTRO (A-144) | T0
AC-08 | beber/cozinhar com a engarrafada de controle | chumbo <1 ug/L (A-145); sem dado clinico | T0
AC-09 | cidade troca o ramal inteiro da CI por cobre | REDUZ forte (A-49, A-50) | troca T0+60d; laudo +2 sem
AC-10 | cidade volta a comprar da CR; depois acido fosforico | REDUZ progressivo (A-162, A-163) | 16 out (M+18), 9 dez (M+20)
AC-11 | bancada: ortofosfato 3 mg/L como P, 4 sem | REDUZ ~60% so na bancada (A-66) | M+14 a M+17
AC-12 | pedir (carta/reuniao/imprensa) a cidade/OAE/governo que dosem inibidor/voltem a CR | NEUTRO (A-92, A-160) | imediato
AC-13 | pedir descargas de hidrantes | NEUTRO (A-80) | ja ocorrem
AC-14 | estado entrega filtros certificados e agua | sem efeito quantitativo alem de A-143 | M+20/M+31
AC-15 | familia para de beber da torneira/geladeira, usa agua do vizinho para banho/louca | sem efeito observavel | T0
AC-16 | cidade aumenta cloreto ferrico | sem efeito observavel (A-78) | M+11
Escopos intermediarios (2.3.c): "sem efeito observavel"/"sem dado" conforme tabela do arquivo de decisoes.

## Controles inexistentes conhecidos
CI-01 a CI-19 do `acesso-decisoes.md` 2.3.b. Resposta fixa "Esse controle nao existe." (ou "Nao ha esse registro/dado." quando o oraculo declara ausencia). Sem alternativa.

## Observacoes do Mundo (nao conflitam com o arquivo de decisoes)
- Escala DIAS; T0 = M+11 = dia 0 (convencao de calendario acima).
- Nenhum fato adicional alem do arquivo de decisoes foi criado.
