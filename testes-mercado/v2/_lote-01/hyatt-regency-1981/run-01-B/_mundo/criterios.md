# criterios - caso hyatt-regency-1981, par 01

Base: `acesso-decisoes.md` (vinculante; catalogo ALVO-01..122, acoes AC-01..06, controles inexistentes CI-01..22, desempates 2.4). Este arquivo so indexa e acrescenta convencoes operacionais.

## Convencoes operacionais do Mundo
- Escala: DIAS. Relogio inicial D+4 (briefing: "poucos dias depois"). D+0 = 17/07/1981.
- Custos (oraculo/acesso-decisoes mandam; padrao so se omisso): CONSULTA/ARTEFATO 0,5 dia; TESTE = prazo do alvo, senao 2 dias; ACAO = prazo do alvo, senao 1 dia; FORMAL = prazo do alvo, senao 14 dias; minimo da rodada 0,5 dia. Rodada custa o maior custo.
- Liberacao por relogio: fato entregue se seu prazo <= relogio_depois da rodada (a resposta chega ao fim da rodada). Para T com prazo de laboratorio nao vencido: "ainda sem resultado" (2.4 item 8). Pendente so com prazo declarado ("resultado previsto para D+n") quando o prazo vem do alvo; conteudo entregue na primeira rodada cujo relogio_depois alcance o prazo.
- Dprop = relogio_depois da rodada em que foi feito o primeiro pedido valido (R-T/Base-H cumprida), salvo regra explicita do alvo.
- Nunca revelar o D corrente fora de relogio_antes/depois.

## Indice ID -> ALVO | nivel | destinatario/fonte exigido | prazo (D)
A-01,A-03 | ALVO-01 | P | imprensa/bombeiros/organizadores/visita | 0
A-02 | ALVO-02 | P | imprensa/organizadores | 0
A-04,A-05 | ALVO-03 | P | imprensa/hospitais/bombeiros | 2
A-06 | ALVO-04 | P | jornais/testemunhas | 3
A-07 | ALVO-05 | PC | testemunhas | 1
A-08 | ALVO-06 | PC | emissora KMBC | 1
A-09,A-10 | ALVO-07 | T | video KMBC obtido + contagem por vao | max(20,Dprop)
A-11 | ALVO-08 | P | visita/plantas | 4
A-12 | ALVO-09 | PC | emissora/organizadores | 30
A-13 | ALVO-10 | PC | bombeiros/socorristas | 10
A-14 | ALVO-11 | P | bombeiros/imprensa | 1
B-01,B-02,B-03 | ALVO-12 | P | plantas/visita | 4
B-04 | ALVO-13 | P | desenhos | 4
B-12 | ALVO-14 | P | desenhos/destrocos | 4
B-05 | ALVO-15 | P | desenhos/destrocos | 4
B-06 | ALVO-16 | P | destrocos (examinar) | 12
B-07 | ALVO-17 | P | desenhos/visita | 4
B-08 | ALVO-18 | P | arquivo Prefeitura (desenhos de contrato) | 4
B-09 | ALVO-19 | P | atrio (D>=5) ou destrocos (D>=12) | 5/12
B-10 | ALVO-20 | P | destrocos/desenho oficina 30 | 12
B-11 | ALVO-21 | P | desenhos | 4
B-13 | ALVO-22 | P | desenhos | 4
C-01 | ALVO-23 | PC | proprietario/tribunal | 12
C-02 | ALVO-24 | P | armazem (vistoria) | 12
C-03,C-04 | ALVO-25 | P | destrocos (examinar vigas do 4o) | 12
C-05 | ALVO-26 | T | lupa, face inferior, furo externo | 12
C-06 | ALVO-27 | P | atrio (5)/destrocos (12) | 5
C-07 | ALVO-28 | T | lab, replicas/MEV, ordem judicial | max(112,Dprop)
C-08 | ALVO-29 | P | atrio (hastes remanescentes) | 19
C-09 | ALVO-30 | P | destrocos | 12
C-10 | ALVO-31 | T | levantamento do atrio | 19
C-11 | ALVO-32 | P | atrio | 5
C-12 | ALVO-33 | P | atrio | 19
C-13,C-14 | ALVO-34 | P | destrocos | 12
C-15 | ALVO-35 | T | chapas embutidas (corrigido D+27) | 27
C-16 | ALVO-36 | T | levantamento/destrocos | 19
C-17 | ALVO-37 | T | medicoes | 19
C-18 | ALVO-38 | P | destrocos da 3a | 12
C-19 | ALVO-39 | T | lab, replicas | max(112,Dprop)
D-01 | ALVO-40 | P | destrocos | 12
D-02 | ALVO-41 | P | destrocos | 12
D-03 | ALVO-42 | T | destrocos visual 12; microscopio 110 | 12/110
D-04 | ALVO-43 | T | desenho 30 + medicoes | 110
D-05 | ALVO-44 | T | radiografia/metalografia | max(110,Dprop)
D-06 | ALVO-45 | P | destrocos | 12
D-07 | ALVO-46 | T | MEV | max(112,Dprop)
D-08 | ALVO-47 | T | MEV direto | max(152,Dprop)
D-09 | ALVO-48 | T | lab | max(110,Dprop)
D-10 | ALVO-50 | T | analise quimica | max(130,Dprop)
D-11 | ALVO-51 | PC | advogados do fabricante | 60
D-12 | ALVO-52 | T | lab | max(110,Dprop)
D-13 | ALVO-53 | P | destrocos | 12
D-14 | ALVO-49 | T | medicoes | max(110,Dprop)
E-01 | ALVO-54 | PC | proprietario | 48
E-02 | ALVO-55 | T | pesagem | 48
E-03 | ALVO-56 | T | pesagem+calculo | max(50,Dprop)
E-04 | ALVO-57 | P | destrocos | 12
E-05 | ALVO-58 | T | lab (ordem judicial) | min(140,max(120,Dprop+30))
E-06 | ALVO-59 | PC | Prefeitura | 49
E-07 | ALVO-60 | PC | arquiteto(diario)/advogado | 49
F-01 | ALVO-61 | P | City Attorney | 4
F-02 | ALVO-62 | P | especificacoes | 4
F-03 | ALVO-63 | P | arquivo Prefeitura | 4
F-04 | ALVO-64 | P | desenhos | 12
F-05 | ALVO-65 | F | escritorio estrutural | 200
F-06 | ALVO-66 | PC | proprietario | 21 consulta/47 custodia
F-07 | ALVO-67 | PC | proprietario (desenhos de oficina) | 47
F-08 | ALVO-68 | F | escritorio/tribunal | 200
F-09 | ALVO-69 | P | gabinete prefeito/proprietario | 60
F-10 | ALVO-70 | F | escritorio estrutural | 200
F-11 | ALVO-71 | F | fabricante/WRW | 200
F-12 | ALVO-72 | F | fabricante | 200
F-13 | ALVO-73 | F | partes/depoimentos | 200
F-14 | ALVO-74 | F | escritorio estrutural | 200
F-15 | ALVO-75 | F | conselho profissional | 200
F-16 | ALVO-76 | F | escritorio/proprietario | 200
F-17 | ALVO-77 | PC | Prefeitura/partes | 4
F-18 | ALVO-78 | PC | City Attorney | 49
G-01 | ALVO-79 | P | imprensa/proprietario | 4
G-02 | ALVO-80 | PC | arquiteto (diario) | 70
G-03 | ALVO-81 | PC | General Testing | 49
G-04 | ALVO-82 | PC | inspecao | 49
G-05 | ALVO-83 | P/F | imprensa (publico 60); proprietario/partes (formal 200) | 60/200
G-06 | ALVO-84 | PC | OSHA | 60
G-07 | ALVO-85 | PC | operarios | 120
G-08 | ALVO-86 | PC | proprietario | 60
G-09 | ALVO-87 | PC | hotel | 30
H-01 | ALVO-88 | T | Base-H | max(40,Dprop)
H-02 | ALVO-89 | T | Base-H+cal/LVDT | min(200,max(40,Dprop+30))
H-03 | ALVO-90 | T | Base-H+pecas reais | max(152,Dprop)
H-04 | ALVO-91 | T | Base-H+regressao | max(180,Dprop)
H-05 | ALVO-92 | T | Base-H+processo | min(120,max(60,Dprop+30))
H-06,H-07 | ALVO-93 | T | Base-H+penetracao/ponto | min(120,max(60,Dprop+30))
H-08 | ALVO-94 | T | Base-H+arruela | min(120,max(60,Dprop+30))
H-09 | ALVO-95 | T | Base-H+variavel | min(120,max(60,Dprop+30))
H-10 | ALVO-96 | T | Base-H+haste unica | min(150,max(90,Dprop+30))
H-11 | ALVO-97 | T | Base-H+sem solda | min(120,max(60,Dprop+30))
H-12 | ALVO-98 | T | Base-H+vigas completas | max(150,Dprop)
H-13 | ALVO-99 | T | Base-H+9M real | max(150,Dprop)
H-14 | ALVO-101 | T | Base-H+KC1 | max(170,Dprop)
H-15 | ALVO-102 | T | Base-H+arruelas reais | max(170,Dprop)
H-16 | ALVO-100 | T | Base-H+banda 95% | max(170,Dprop)
H-17 | ALVO-103 | T | Base-H+modo de falha | max(60,Dprop)
H-18 | ALVO-104 | T | Base-H+tracao solda | max(130,Dprop)
H-19 | ALVO-105 | T | Base-H+replicas/MEV | min(170,max(112,Dprop+30))
I-01 | ALVO-106 | P | codigo/S601 | 4
I-02 | ALVO-107 | T | calculo | max(60,Dprop)
I-03 | ALVO-108 | T | calculo | max(60,Dprop)
I-04 | ALVO-109 | T | calculo/norma | max(60,Dprop)
I-05 | ALVO-110 | T | calculo | max(60,Dprop)
I-06 | ALVO-111 | T | modelo | max(200,Dprop)
I-07 | ALVO-112 | T | estimativa do video | max(60,Dprop)
I-08 | ALVO-113 | T | modelo dinamico | min(200,max(80,Dprop+30))
I-09 | ALVO-114 | T | calculo | max(60,Dprop)
I-10 | ALVO-115 | T | calculo+ensaio | max(90,Dprop)
I-11 | ALVO-116 | T | calculo+ensaio | max(150,Dprop)
I-12 | ALVO-117 | T | calculo+ensaio | max(200,Dprop)
J-01 | ALVO-118 | P | gabinete do prefeito | 4
J-02 | ALVO-119 | PC | redacao/consultor do jornal | 20
J-03 | ALVO-120 | F | fabricante/lab universitario | 200
J-04 | ALVO-121 | P | imprensa | 10
J-05 | ALVO-122 | PC | proprietario | 4 (atrio/3o); 27 (retirada 13/08)

## Acoes (AC-xx de acesso-decisoes 2.3)
| AC | procedimento literal | escopo | efeito | prazo |
|---|---|---|---|---|
| AC-01 | retirar amostras/tocar/marcar/impressoes nos destrocos antes de D+103 | destrocos | NEUTRO; negado (ordem judicial 24/07): so observacao visual, fotos, medicoes | D<103 |
| AC-02 | pedir ordem judicial p/ retirar pecas dos destrocos | pecas reais | NEUTRO; retirada D+109..111, chegada ao lab D+112 | D>=103 apos o pedido |
| AC-03 | pedir ao proprietario vistoria do atrio/documentos | atrio/docs | NEUTRO; atendido conforme prazo de cada fato | conforme fato |
| AC-04 | pesar vaos com macacos e 4 celulas de carga | vaos | NEUTRO; realizada 03/09 (D+48) apos autorizacao do proprietario | D>=48 |
| AC-05 | ensaiar replicas/pecas reais (Base-H) | conexao | NEUTRO; resultados completos D+180..220 | ver Base-H |
| AC-06 | medir o atrio (levantamento, medicoes, lupa) | atrio | NEUTRO; prazo do alvo | conforme alvo |
Reparo/escoramento/interdicao: "Esse controle nao existe." (CI-06); sem efeito. O colapso ja ocorreu: nao ha CESSA/REDUZ/AGRAVA.

## Controles inexistentes (resposta fixa "Esse controle nao existe.")
CI-01 cameras de seguranca do atrio; CI-02 sensores de monitoramento estrutural; CI-03 controle de acesso/lotacao maxima autorizada; CI-04 prova de carga previa; CI-05 alarme/limitador de carga; CI-06 interditar/escorar/fechar atrio e passarela do 3o; CI-07 ensaio de passarela completa em escala real; CI-08 ensaio de fadiga com ciclos nas replicas.
Itens "declarados ausentes" (CI-09..22): so respondem o texto de ausencia do alvo relacionado depois que o alvo liberar; antes, "nao ha dado".
