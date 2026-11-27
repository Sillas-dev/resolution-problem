# criterios.md - caso vw-dieselgate-2014, par 01 (Mundo; engenheiro nunca ve)

Fonte: acesso-decisoes.md (vinculante) + oraculo.md. Escala: DIAS. Relogio inicial D+0 (T0). Eventos datados (out/2014 em diante) so liberam se o relogio de calendario os alcancar; como T0 nao tem data de calendario no oraculo, vale o desempate "duvida -> nao libera" para fatos datados, salvo se o engenheiro consumir prazos que claramente os alcancem (registrar no log).
Padroes de custo (dias): CONSULTA/ARTEFATO 0,5; TESTE = prazo do oraculo (estrada 1-2 sem = 14 d; dinamometro certificacao 2-4 sem = 28 d; scanner/inspecao imediato = 0,5 d; ureia 14 d; universitario R2 = 14 d); ACAO = prazo ou 1 d; FORMAL = prazo ou 14 d; contato com fabricante: resposta formal 14-28 d (usar 28 d p/ resposta formal; I-01 imediato); entrega ao regulador: primeira reacao 14 d.

## Criterios por ID
ID | nivel | quem/artefato exigido | condicao objetiva | sinonimos | ALVO
A-01 | P | qualquer | pergunta norma/categoria de certificacao | docs de certificacao | ALVO-01
A-02,A-03,A-04,A-06 | P | qualquer | config/origem/rodagem dos veiculos | dados da campanha | ALVO-02
A-05 | PC | equipe de ensaio | nomeia equipe de ensaio + codigos de falha/luzes | registro do scanner | ALVO-32
A-07 | P | qualquer | combustivel usado | laudo | ALVO-03
A-08,L-01 | P | qualquer | massas / inercia / se explica | planilha de massas | ALVO-04
A-09,B-10 | P | qualquer | consumo certificado/medido | guia de consumo | ALVO-05
A-10,K-01 | P | qualquer | limites NOx, mercado diesel | regulamentos | ALVO-06
A-11 | PC | coordenador do lab universitario | prazo/custo/agenda de ensaio | coordenacao/lab universitario | ALVO-33
B-01,D-01 | P | qualquer | instrumentacao/verificacoes | | ALVO-07
B-02,B-03 | P | qualquer | rotas/matriz | | ALVO-08
B-04..B-07,H-01 | P | qualquer | NOx em estrada | | ALVO-09
C-01,C-02 | P | qualquer | efeito rota/cidade/altitude nos dados | | ALVO-10
B-08,L-03 | P | qualquer | cruzeiro plano | | ALVO-11
B-09,B-11,C-11 | P | qualquer | CO/THC/particulas | | ALVO-12
B-12,C-10,L-05,E-05 | P | qualquer | regeneracao DPF | | ALVO-13
C-04 | P | qualquer | temperatura/clima da campanha | | ALVO-14
C-08,C-09 | P | qualquer | dinamica de conducao vs ciclos | | ALVO-15
D-02,D-03 | P | qualquer | validacao PEMS vs CVS | | ALVO-16
E-01,E-03,E-04,E-08,L-04 | P | qualquer | resultados dinamometro | | ALVO-17
E-02,E-07 | P | qualquer | fria/quente, condicoes lab | | ALVO-18
E-06 | P | qualquer | CO2 dinamometro | | ALVO-19
H-02,L-02 | P | qualquer | A vs B vs C | | ALVO-20
H-03 | P | qualquer | estudos europeus | | ALVO-21
J-01,J-02 | P | qualquer | ciclos/procedimentos certificacao | | ALVO-22
J-03 | P | qualquer | exigencia PEMS | | ALVO-23
J-04 | P | qualquer | regra de dispositivos/AECD | | ALVO-24
K-02,K-03 | P | qualquer | LNT/SCR | | ALVO-25
K-04 | P | qualquer | mercado do fabricante | | ALVO-26
I-09 | P | qualquer | marketing | | ALVO-27
L-07 | P | qualquer | generalizacao | | ALVO-28
I-06 | P/PC | recall: qualquer; conteudo tecnico: regulador; relogio dez/2014 | | | ALVO-29
M-11 | P | processos; relogio apos 2017 | | | ALVO-30
M-12 | P | reguladores; relogio apos set/2015 | | | ALVO-31
C-03 | PC | equipe de ensaio | repetibilidade | | ALVO-34
D-04 | PC | equipe de ensaio | erro do PEMS NOx | | ALVO-35
D-05 | PC | equipe de ensaio | dados 1 Hz de B | | ALVO-36
H-04 | PC | grupo de pesquisa | outros diesel EUA | | ALVO-37
I-01,I-04 | PC | assuntos regulatorios do fabricante | primeiro contato | | ALVO-38
I-02 | PC | idem | pede estrategia | | ALVO-39
I-03 | PC | idem | por que difere | | ALVO-40
I-05 | PC | regulador estadual; out/2014 | | | ALVO-41
I-08 | PC | regulador estadual; ago/2015 | | | ALVO-42
J-05 | PC | regulador estadual/federal | entrega formal | | ALVO-43
J-06 | PC | regulador; 2014 | | | ALVO-44
K-05 | PC | direcao do grupo | hipotese inicial | | ALVO-45
L-06,L-08 | PC | locadoras/proprietario | manutencao | | ALVO-46
L-09 | PC | direcao do grupo | acesso a codigo | | ALVO-47
L-10 | PC | equipe de ensaio / lab de analise | diesel outros postos | | ALVO-48
C-05 | TE | equipe de ensaio | ALVO-49
C-06 | TE | | ALVO-50
C-07 | TE | | ALVO-51
C-12 | TE | | ALVO-52
F-01 | TE | lab certificacao | ALVO-53
F-02 | TE | | ALVO-54
F-03 | TE | | ALVO-55
F-04 | TE | | ALVO-56
F-05 | TE | | ALVO-57
F-06 | TE | equipe de ensaio | ALVO-58
F-07 | TE | | ALVO-59
F-08 | TE | lab universitario | ALVO-60
G-01,G-02 | TE | veiculo | ALVO-61
G-03 | TE | | ALVO-62
G-05 | TE | | ALVO-63
G-06 | TE | | ALVO-64
H-05 | TE | | ALVO-65
I-07 | TE | relogio jan/2015 | ALVO-66
G-04 | IF | | ALVO-67
J-07 | IF | | ALVO-68
J-08 | IF | | ALVO-69
J-09 | IF | | ALVO-70
M-01,M-02 | IF | | ALVO-71
M-03 | IF | | ALVO-72
M-04 | IF | | ALVO-73
M-05 | IF | processo criminal | ALVO-74
M-06 | IF | | ALVO-75
M-07 | IF | | ALVO-76
M-08 | IF | | ALVO-77
M-09 | IF | | ALVO-78
M-10 | IF | | ALVO-79
(IF0: ALVO-43 liberado + destinatario da funcao + relogio alcancou + conteudo especifico)

## Acoes (G-xx): todas NEUTRO
G-01 scanner OBD generico ler codigos/monitores | A/B/C | sem codigos; monitores completos | imediato
G-02 PIDs ao vivo | lista de PIDs, sem modo de calibracao; ureia em B | imediato
G-03 ferramenta do fabricante, ler ID do software | so codigos de versao | imediato
G-04 ler memoria da ECU com terceiros | nao e possivel | imediato
G-05 inspecao fisica do escapamento A e B | integro, sem adulteracao/vazamento; ureia coerente | imediato
G-06 medir consumo de ureia de B em estrada | compativel com SCR continuo, menor que manual | 1-2 semanas

## Controles inexistentes (resposta "Esse controle nao existe.")
Declarados (texto do alvo): PID de modo de calibracao; logica interna via ferramenta do fabricante; memoria ECU terceiros; acesso proprio a codigo.
Previsiveis: interruptor geral/desligar logica; forcar modo de ensaio/laboratorio; rollback de calibracao; reflash proprio; forcar regeneracao DPF; comando de dosagem de ureia/LNT; PID de NOx; suspender vendas/recall/multar; instalar atualizacao do recall por conta propria; intimar fabricante antes de investigacao formal.
Escopos intermediarios: conforme tabela 2.3 do acesso-decisoes.md.
