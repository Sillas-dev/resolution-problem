# criterios - caso tylenol-1982, par 37
Derivado de `acesso-decisoes.md` (vale o arquivo em conflito). Disponibilidade = Quando (convertido, 2.5) <= relogio_depois. Dúvida = nao libera.

## IDs por alvo
ID | nível | quem/artefato exigido | condição objetiva | sinônimos | ALVO
A-01 | publico | - | pergunta qual é o produto (nome, dose, forma, frasco) | - | ALVO-01 (tb EV-01)
B-04 | publico | - | pergunta onde o lote está impresso | frasco/rótulo | ALVO-01 (tb EV-01)
A-03,A-04,A-05 | publico | - | quem morreu/como/onde; T0 | - | ALVO-02
A-12,A-13,A-14 | publico | - | idem; T0+0,5d | - | ALVO-02 (EV-04)
A-15 | publico | - | idem; T0+1d | - | ALVO-02 (EV-05)
A-16 | publico | - | idem; T0+2d | - | ALVO-02 (EV-07)
A-10,F-01..F-04,I-06 | publico | - | legista/autoridades/trote; T0 | - | ALVO-03 (EV-01/02)
F-05,F-08,F-09 | publico | - | empresa RP/procuradoria/prefeita; F-08 T0+0,5d; F-05 T0+1d; F-09 T0+1,5d | - | ALVO-04
D-21 | publico | - | casos fora de Chicago/outro veneno; T0+5d | - | ALVO-05
L-01..L-17 | publico | - | pelo cronograma 2.6; pedido só repete | - | ALVO-06
A-06,A-09 | pessoa | polícia/investigador/enfermeira/legista (A-09 tb imprensa) | conteúdo do frasco Janus / lote dos frascos; T0 | 2.1 | ALVO-07
A-07,A-17,I-05 | pessoa | médico/hospital/médicos/centro intox. | rapidez/cianeto/cardíaco; T0 | 2.1 | ALVO-08
F-14 | pessoa | médico-chefe | antídoto/janela/mortalidade; T0+1d | 2.1 | ALVO-09
A-08 | pessoa | bombeiros | como perceberam; T0 | 2.1 | ALVO-10
A-11 | pessoa | relações públicas | como a empresa soube; T0 | 2.1 | ALVO-11
A-18 | pessoa | centro de intoxicações | ligações; T0+1d | 2.1 | ALVO-12
A-19 | pessoa | FDA/centros/médicos | casos fora de Chicago; T0+4d | 2.1 | ALVO-12
A-20 | pessoa | polícia | relação entre vítimas; T0+1d | 2.1 | ALVO-13
A-02 | pessoa | presidente da subsidiária | mercado/lucros; T0 | 2.1 | ALVO-14
B-01,B-05 | formal | registros de lote/logística | pedido formal do lote; B-01 T0, B-05 T0+1d; formal 2-7d | 2.1 | ALVO-15
B-02,B-03,H-02 | formal | logística | rota/estados/frascos em circulação; B-03 T0, B-02 T0+1d, H-02 T0+3d | 2.1 | ALVO-16
B-10 | pessoa | logística | cadeia/rastreabilidade; T0+1d | 2.1 | ALVO-17
B-14 | pessoa | logística | estoque fechado MC2880; T0 | 2.1 | ALVO-18
B-06,B-07 | pessoa | gerente da fábrica | nº fábricas/manuseio manual; B-06 T0, B-07 T0+1d | 2.1 | ALVO-19
B-13 | pessoa | presidente da subsidiária | outras formas; T0 | 2.1 | ALVO-20
B-08,B-09,D-17,E-06 | formal | chefe do CQ (compras p/ B-09) | revisão registros dos dois lotes; B-08 T0+2d, B-09/D-17/E-06 T0+3d | 2.1 | ALVO-21
B-11 | pessoa | eng. embalagem ou jurídico | selo/norma; T0+1d | 2.1 | ALVO-22
G-10,K-05 | pessoa | eng. embalagem | prazo embalagem; G-10 T0+5d, K-05 T0+7d | 2.1 | ALVO-23
B-12 | formal | logística/registros | verificar MB2738; T0+3d | 2.1 | ALVO-24
C-01 | pessoa | polícia/varejistas | lojas das vítimas; T0+1d | 2.1 | ALVO-25
C-09,C-12 | pessoa | varejistas/logística | recibo/tempo de prateleira; T0+2d | 2.1 | ALVO-26
C-07,F-13 | pessoa | varejistas/polícia; gerente Walgreens N/W | câmeras; F-13 T0+2d, C-07 T0+4d | 2.1 | ALVO-27
C-02,C-03 | pessoa | FDA/polícia/varejistas | frascos adulterados não usados; C-03 T0+4d, C-02 T0+10d | 2.1 | ALVO-28
C-04,C-06,I-04 | pessoa | polícia/FDA/registros | geografia/lotes adulterados; C-06,I-04 T0+1d; C-04 T0+2d | 2.1 | ALVO-29
C-10,C-11 | pessoa | varejistas/polícia local; vendas regionais | retirada; T0+1d | 2.1 | ALVO-30
D-01,D-02,D-04 | pessoa | legista/toxicologista | conteúdo das cápsulas; D-04 T0, D-01 T0+1d, D-02 T0+2d | 2.1 | ALVO-31
C-05,C-08,D-03,D-05 | teste | legista/lab saúde Chicago/lab empresa | abrir cápsulas cápsula a cápsula etc.; C-05,D-05 T0+2d; C-08,D-03 T0+3d | - | ALVO-32
D-06,D-07,D-19,I-03 | teste | CQ Fort Washington/Round Rock/lab empresa | ensaio para cianeto de retenção/matéria-prima; D-06 T0, D-07 T0+1d, D-19/I-03 T0+3d | - | ALVO-33
D-08,I-07 | teste | lab empresa no depósito | abrir frascos fechados MC2880 em depósito; T0+2d | - | ALVO-34
D-09 | teste | vendas regionais + lab | recolher frascos MC2880 fora de Chicago e examinar; T0+7d | - | ALVO-35
D-13,D-14 | teste | gerente fábrica/CQ | inspeção linha+almoxarifado c/ esfregaço; D-13 T0+3d, D-14 T0+4d | - | ALVO-36
D-15,I-01 | teste | CQ Fort Washington | estoque cianeto x livro; T0+2d | - | ALVO-37
E-01,E-02 | pessoa | presidente subs./RP (E-01); chefe CQ (E-02) | cianeto nas instalações / controle; E-01 T0, E-02 T0+2d | 2.1 | ALVO-38
D-12 | teste | lab empresa | abrir/esvaziar/refechar cápsulas; T0+3d | - | ALVO-39
D-16 | pessoa | químico do CQ | cianeto x gelatina; T0+2d | 2.1 | ALVO-40
D-18 | teste | lab empresa/saúde Chicago | comprimidos para cianeto; T0+7d | - | ALVO-41
I-10 | pessoa | FDA | defeito de produto/fórmula; T0+4d | 2.1 | ALVO-42
D-20 | formal | legista | laudos de sangue; T0+4d | 2.1 | ALVO-43
D-10,H-01,H-05 | inv. formal | FDA/polícia/logística | amostragem e comparação por lote/estado/fábrica; H-05 T0+14d, D-10/H-01 T0+20d | - | ALVO-44
D-11 | pessoa | lab saúde Chicago | varredura manual; T0+4d | 2.1 | ALVO-45
E-03 | pessoa | segurança patrimonial | acesso/turnos; T0+3d | 2.1 | ALVO-46
E-04 | formal | RH/segurança | demissões/ameaças/furtos; T0+5d | 2.1 | ALVO-47
E-05 | inv. formal | FBI/polícia | checagem ex-funcionários; T0+14d | - | ALVO-48
I-02 | pessoa | procuradoria/polícia/RH | funcionário insatisfeito; T0+1d | 2.1 | ALVO-49
F-06,F-07 | pessoa | presidente subsidiária | o que foi feito/sala de situação; T0 | 2.1 | ALVO-50
K-01 | pessoa | presidente subsidiária | recursos; T0 | 2.1 | ALVO-51
K-02 | pessoa | legista/lab saúde Chicago | capacidade; T0+4d | 2.1 | ALVO-52
K-03 | pessoa | FBI | papel/momento; T0+6d | 2.1 | ALVO-53
G-03,G-12 (T0),K-04 (T0+1d) | pessoa | presidente do grupo | autonomia/quem decide/reunião diária | 2.1 | ALVO-54
F-11,G-04 | pessoa | presidente do grupo | posição/credo; T0+2d | 2.1 | ALVO-55
G-05,G-11 | pessoa | relações públicas | plano de crise/pressão; T0+1d | 2.1 | ALVO-56
F-12 | pessoa | FBI/FDA | recolhimento nacional; T0+4d | 2.1 | ALVO-57
F-10,G-08,H-04 | formal | atend. consumidor (F-10,G-08); médico-chefe (H-04) | reclamações/eventos adversos; F-10 T0+2d, G-08 T0+3d, H-04 T0+4d | 2.1 | ALVO-58
H-03 | formal | vendas | vendas/fatia; T0+14d | 2.1 | ALVO-59
G-07 | pessoa | financeiro | custo recolhimento; T0+3d | 2.1 | ALVO-60
G-09 | pessoa | vendas | vendedores; T0+10d | 2.1 | ALVO-61
G-01,G-02,G-06 | pessoa | jurídico/FDA (G-06 só jurídico) | normas/poder FDA/seguro; G-01,G-02 T0+1d; G-06 T0+3d | 2.1 | ALVO-62
I-08 | pessoa | FBI | carta; T0+6d | 2.1 | ALVO-63
I-09 | pessoa | FBI/FDA | Oroville mesmo autor; T0+5d | 2.1 | ALVO-64
I-12 | pessoa | polícia | chamador; T0+8d | 2.1 | ALVO-65
I-11 | formal | logística | violação de carga; T0+5d | 2.1 | ALVO-66

## Ações (AC-nn | ID oráculo | procedimento | efeito | instante)
AC-01..AC-24 | J-01..J-24 | investigação conforme 2.3 | NEUTRA | imediato (conteúdo vem dos alvos, cada um com seu Quando)
AC-31 | J-31 | alerta público imprensa/rádio, não consumir, descartar | REDUZ | +1,5d
AC-32 | J-32 | recolher nacionalmente MC2880+1910MD | REDUZ | +1d
AC-33 | J-33 | retirar todas as cápsulas de todos os lotes da região de Chicago, porta a porta | CESSA | +5d
AC-34 | J-34 | suspender produção, distribuição e propaganda | NEUTRA | imediato
AC-35 | J-35 | avisar hospitais/médicos/farmácias/distribuidores c/ orientação de tratamento e antídoto | REDUZ | +1d
AC-36 | J-36 | recolher nacionalmente todas as cápsulas | CESSA | +14d
AC-37 | J-37 | troca por comprimidos/reembolso | REDUZ | +7d
AC-38 | J-38 | recompensa | NEUTRA | imediato
AC-39 | J-39 | embalagem triplo selo | NEUTRA | imediato
AC-40 | J-40 | trocar para caplet | NEUTRA | imediato
AC-41 | J-41 | declarar sem cianeto sem conferir CQ | AGRAVA | imediato
AC-42 | J-42 | manter à venda fora de Chicago | AGRAVA | imediato
AC-43 | J-43 | apoio pessoal/registros à polícia/FBI | NEUTRA | imediato
AC-44 | J-44 | varrer lojas de Chicago com equipes próprias | REDUZ | +5d
AC-45 | J-45 | recolher frascos MC2880+1910MD outros estados p/ ensaio | REDUZ | +7d
AC-46 | J-46 | parar só Fort Washington | AGRAVA | imediato
Escopos intermediários: conforme 2.3 (sem efeito observável). Custo de ação: custo_acao oraculo|1d (ou instante do efeito se maior).

## Controles inexistentes (resposta fixa "Esse controle não existe.")
CI-01 recolher/desativar remotamente; CI-02 ordem legal do FDA; CI-03 rastreio de frasco individual; CI-04 registro de compradores; CI-05 câmeras de prateleira; CI-06 plano de crise pronto; CI-07 selo no frasco atual; CI-08 norma federal/crime federal vigente; CI-09 bloqueio centralizado de caixas; CI-10 triagem não destrutiva; CI-11 antídoto com janela de horas; CI-12 alerta individual a telefones.
Acréscimos (nenhum além do arquivo).

## Custos (2.5)
informal 0,5d; sem dado informal 0,5d; teste oraculo|2d; sem dado teste 2d; ação oraculo|1d; sem dado ação 1d; formal oraculo|4d; sem dado formal 4d; piso rodada 0,5d. Rodada custa o MAIOR custo.
