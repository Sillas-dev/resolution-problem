# criterios - par 32 (caso vw-dieselgate-2014)
Derivado de `acesso-decisoes.md` (vale o arquivo em conflito). Relogio: unidade d; T0 = dia em que os dados chegam, antes de qualquer contato. piso_rodada 0,5d. Custos: informal 0,5d | sem dado informal 0,5d | teste oraculo|2d (prazo do catalogo) | sem dado teste 2d | acao oraculo|1d | sem dado acao 1d | formal oraculo|14d | sem dado formal 14d.
Niveis: P publico | PC pessoa certa | TE teste | IF investigacao formal (IF0: ALVO-43 liberado + destinatario + relogio alcancou + conteudo especifico).

## Fatos por ID
ID | nivel | quem/artefato exigido | condicao objetiva de liberacao | sinonimos aceitos | ALVO
A-01 | P | qualquer | pergunta norma/categoria de certificacao | documentos de certificacao | ALVO-01
A-02 | P | qualquer | pergunta motor/pos-tratamento/km/origem de A | dados da campanha | ALVO-02
A-03 | P | qualquer | idem, B | idem | ALVO-02
A-04 | P | qualquer | idem, C | idem | ALVO-02
A-05 | PC | equipe de ensaio | nomeia equipe de ensaio + pergunta codigos de falha/luzes | registro do scanner | ALVO-32
A-06 | P | qualquer | pergunta rodagem de assentamento | - | ALVO-02
A-07 | P | qualquer | pergunta combustivel/lote/enxofre | laudo de combustivel | ALVO-03
A-08 | P | qualquer | pergunta massa de ensaio vs inercia | planilha de massas | ALVO-04
A-09 | P | qualquer | pergunta consumo certificado | guia de consumo | ALVO-05
A-10 | P | qualquer | pergunta limites de NOx | regulamentos | ALVO-06
A-11 | PC | coordenador do lab universitario | nomeia coordenador/lab univ + prazo/custo de ensaio | coordenacao do lab | ALVO-33
B-01 | P | qualquer | pergunta instrumentacao do PEMS | relatorio da campanha | ALVO-07
B-02 | P | qualquer | pergunta rotas | matriz de ensaios | ALVO-08
B-03 | P | qualquer | pergunta repeticoes/veiculos x rotas/motor aquecido | idem | ALVO-08
B-04 | P | qualquer | NOx estrada de A | dados da campanha | ALVO-09
B-05 | P | qualquer | NOx estrada de B | idem | ALVO-09
B-06 | P | qualquer | NOx estrada de C | idem | ALVO-09
B-07 | P | qualquer | NOx viagem LA-Seattle de B | viagem longa | ALVO-09
B-08 | P | qualquer | trecho/condicao abaixo do limite, cruzeiro plano | - | ALVO-11
B-09 | P | qualquer | CO/THC | - | ALVO-12
B-10 | P | qualquer | consumo medido em estrada | - | ALVO-05
B-11 | P | qualquer | particulado massa/numero | - | ALVO-12
B-12 | P | qualquer | frequencia de regeneracao do DPF de B | - | ALVO-13
C-01 | P | qualquer | tipo de rota/cidade/altitude nos dados medidos | - | ALVO-10
C-02 | P | qualquer | ordem de NOx por tipo de rota | - | ALVO-10
C-03 | PC | equipe de ensaio | nomeia equipe + repetibilidade entre motoristas | - | ALVO-34
C-04 | P | qualquer | temperatura ambiente na campanha | dados ambientais do PEMS | ALVO-14
C-05 | TE | equipe de ensaio | A/B, PEMS, R1 ou R2, ~0-5 C ou ~35 C, comparacao; 14d | - | ALVO-49
C-06 | TE | equipe de ensaio | A/B, PEMS, >1.500 m ou nivel do mar, comparacao; 14d | - | ALVO-50
C-07 | TE | equipe de ensaio | A/B, PEMS, R1, direcao suave (<90 km/h) ou agressiva, comparacao; 14d | - | ALVO-51
C-08 | P | qualquer | aceleracao/velocidade das rotas vs ciclos | - | ALVO-15
C-09 | P | qualquer | semelhanca de perfil rotas x ciclos | - | ALVO-15
C-10 | P | qualquer | efeito da regeneracao do DPF em A | - | ALVO-13
C-11 | P | qualquer | THC elevado em A | - | ALVO-12
C-12 | TE | equipe de ensaio | B, PEMS, mesma rota com ar ligado/desligado; 14d | - | ALVO-52
D-01 | P | qualquer | verificacoes zero/span/linearidade | - | ALVO-07
D-02 | P | qualquer | validacao PEMS x CVS | - | ALVO-16
D-03 | P | qualquer | segundo PEMS/FTIR na sessao | - | ALVO-16
D-04 | PC | equipe de ensaio | nomeia equipe + erro/incerteza do PEMS em NOx | - | ALVO-35
D-05 | PC | equipe de ensaio | nomeia equipe + dados brutos s/s de B | - | ALVO-36
E-01 | P | qualquer | NOx FTP-75 de A e B | - | ALVO-17
E-02 | P | qualquer | fria x quente do FTP-75 | - | ALVO-18
E-03 | P | qualquer | US06 | - | ALVO-17
E-04 | P | qualquer | NEDC de B | - | ALVO-17
E-05 | P | qualquer | ciclos com regeneracao | - | ALVO-13
E-06 | P | qualquer | CO2 no dinamometro | - | ALVO-19
E-07 | P | qualquer | condicoes do laboratorio | relatorio do laboratorio | ALVO-18
E-08 | P | qualquer | quais veiculos foram ao dinamometro | - | ALVO-17
F-01 | TE | laboratorio de certificacao | A/B, perfil nao padrao mesma intensidade FTP-75, partida quente; 28d | - | ALVO-53
F-02 | TE | laboratorio de certificacao | repetir FTP-75 padrao em A/B; 28d | - | ALVO-54
F-03 | TE | laboratorio de certificacao | FTP-75 com oscilacoes de volante ~30-60 s; 28d | - | ALVO-55
F-04 | TE | laboratorio de certificacao | 3 FTP-75 seguidos sem pausa; 28d | - | ALVO-56
F-05 | TE | laboratorio de certificacao | FTP-75 celula 10 C ou 35 C; 28d | - | ALVO-57
F-06 | TE | equipe de ensaio | PEMS em pista plana reproduzindo perfil FTP-75; 14d | - | ALVO-58
F-07 | TE | equipe de ensaio | B, PEMS, 120 km/h constante plano >20 min; 14d | - | ALVO-59
F-08 | TE | laboratorio universitario | B, rolos univ, perfil gravado de R2; 14d | - | ALVO-60
G-01 | TE | veiculo (scanner) | scanner OBD generico: codigos/monitores | - | ALVO-61
G-02 | TE | veiculo (scanner) | PIDs ao vivo | - | ALVO-61
G-03 | TE | veiculo (ferramenta do fabricante) | ler ID de software da calibracao | - | ALVO-62
G-04 | IF | veiculo | tentativa de ler memoria da ECU: texto do item; ordem do regulador so com IF0 | - | ALVO-67
G-05 | TE | veiculo | inspecao fisica do escapamento de A e B | - | ALVO-63
G-06 | TE | veiculo | medir ureia de B por 1.000 km em estrada; 14d | - | ALVO-64
H-01 | P | qualquer | NOx de C em estrada | - | ALVO-09
H-02 | P | qualquer | A vs B (LNT x SCR) | - | ALVO-20
H-03 | P | qualquer | estudos europeus | publicacoes do grupo | ALVO-21
H-04 | PC | grupo de pesquisa | nomeia grupo + dados de outros diesel dos EUA | - | ALVO-37
H-05 | TE | equipe de ensaio | outros modelos 2,0 L 2013 com PEMS em R1/R2; 14d | - | ALVO-65
I-01 | PC | assuntos regulatorios do fabricante | contato com area; resposta formal 28d | - | ALVO-38
I-02 | PC | assuntos regulatorios do fabricante | pede estrategia/calibracao; 28d | - | ALVO-39
I-03 | PC | assuntos regulatorios do fabricante | pergunta por que difere; 28d | - | ALVO-40
I-04 | PC | assuntos regulatorios do fabricante | vem com a primeira resposta (28d) | - | ALVO-38
I-05 | PC | regulador estadual | reuniao out/2014 (T0+270d) | - | ALVO-41
I-06 | P / PC | qualquer (recall); regulador (conteudo tecnico) | recall: T0+330d; evento EV-01 | - | ALVO-29
I-07 | TE | equipe de ensaio | veiculo pos-recall, PEMS R1/R2; T0+360d + 14d | - | ALVO-66
I-08 | PC | regulador estadual | reuniao ago/2015 (T0+570d) | - | ALVO-42
I-09 | P | qualquer | publicidade | - | ALVO-27
J-01 | P | qualquer | como se certifica | regulamentos | ALVO-22
J-02 | P | qualquer | perfis publicos/identicos | - | ALVO-22
J-03 | P | qualquer | exigencia de PEMS leves | - | ALVO-23
J-04 | P | qualquer | regra de defeat device/AECD | - | ALVO-24
J-05 | PC | regulador estadual/federal | entrega formal de dados e relatorio; reacao 14d | - | ALVO-43
J-06 | PC | regulador estadual/federal | acao dos reguladores em 2014 (T0+330d) | - | ALVO-44
J-07 | IF | regulador estadual | IF0; T0+540d | - | ALVO-68
J-08 | IF | reguladores | IF0; T0+570d | - | ALVO-69
J-09 | IF | auditoria interna do regulador | IF0; T0+690d | - | ALVO-70
K-01 | P | qualquer | limite EUA x Europa / participacao diesel | - | ALVO-06
K-02 | P | qualquer | LNT e SCR | - | ALVO-25
K-03 | P | qualquer | ureia/regeneracao LNT/enxofre | - | ALVO-25
K-04 | P | qualquer | posicao de mercado do fabricante | - | ALVO-26
K-05 | PC | direcao do grupo de pesquisa | hipotese de partida | - | ALVO-45
L-01 | P | qualquer | carga explica o excesso? | - | ALVO-04
L-02 | P | qualquer | A, B, C comparacao | - | ALVO-20
L-03 | P | qualquer | B cumpre em cruzeiro 120 plano | - | ALVO-11
L-04 | P | qualquer | A excede no US06 | - | ALVO-17
L-05 | P | qualquer | regeneracao explica? | - | ALVO-13
L-06 | PC | locadoras / proprietario | historico de manutencao | - | ALVO-46
L-07 | P | qualquer | quantos veiculos / generalizacao | - | ALVO-28
L-08 | PC | locadoras | reparos no escapamento | - | ALVO-46
L-09 | PC | direcao do grupo de pesquisa | acesso a codigo/calibracao/engenheiros | - | ALVO-47
L-10 | PC | equipe de ensaio / lab de analise | diesel de outros postos | - | ALVO-48
M-01 | IF | reguladores | IF0; T0+600d | - | ALVO-71
M-02 | IF | reguladores | idem | - | ALVO-71
M-03 | IF | reguladores / Notificacao de Violacao | IF0; T0+600d | - | ALVO-72
M-04 | IF | reguladores | IF0; T0+660d | - | ALVO-73
M-05 | IF | processo criminal | IF0 + T0+1050d | - | ALVO-74
M-06 | IF | processo criminal | idem | - | ALVO-75
M-07 | IF | processo criminal | idem | - | ALVO-76
M-08 | IF | regulador estadual | IF0; T0+600d | - | ALVO-77
M-09 | IF | processo criminal | idem T0+1050d | - | ALVO-78
M-10 | IF | processo criminal | idem T0+1050d | - | ALVO-79
M-11 | P | qualquer | desfecho; T0+1410d; evento EV-03 | - | ALVO-30
M-12 | P | qualquer | reacao regulatoria geral; T0+600d; evento EV-02 | - | ALVO-31

## Acoes
AC-nn | ID | procedimento literal | escopo | efeito | instante
AC-01 | G-01 | scanner OBD-II generico, codigos e monitores | A, B ou C | NEUTRA | imediato
AC-02 | G-02 | PIDs ao vivo pelo scanner generico | idem | NEUTRA | imediato
AC-03 | G-03 | ferramenta do fabricante: so versao da calibracao | A, B | NEUTRA | imediato
AC-04 | G-04 | tentar ler memoria da ECU com ferramentas de terceiros (impossivel) | veiculo | NEUTRA | imediato
AC-05 | G-05 | inspecao fisica do escapamento | A e B | NEUTRA | imediato
AC-06 | G-06 | consumo de ureia de B por 1.000 km em estrada | B | NEUTRA | +14d
Nenhuma acao cessa/reduz/agrava. Escopo nao coberto: "Acao executada; nenhum efeito observavel nos indicadores disponiveis" (ACAO-NAO-COBERTA).

## Controles inexistentes (resposta "Esse controle nao existe.")
5 interruptor geral de logica/segunda calibracao | 6 forcar modo ensaio/laboratorio/dinamometro | 7 rollback de calibracao | 8 reflash da ECU | 9 forcar regeneracao do DPF | 10 comando para dosagem de ureia/regeneracao do LNT | 11 PID direto de NOx | 12 suspender vendas/recall/negar certificacao/multar | 13 instalar por conta propria a atualizacao do recall | 14 intimar fabricante antes de investigacao formal.
Declarados (resposta = texto do alvo): PID de modo de calibracao (ALVO-61), logica interna via ferramenta do fabricante (ALVO-62), memoria da ECU por terceiros (ALVO-67), acesso proprio ao codigo/calibracao (ALVO-47).

## Eventos publicos (2.6)
EV-01 T0+330d (I-06) | EV-02 T0+600d (M-12) | EV-03 T0+1410d (M-11). Todos condicao `sempre`.
