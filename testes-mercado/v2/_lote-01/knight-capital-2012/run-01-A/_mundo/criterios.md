# criterios de liberacao - knight-capital-2012 (par 01)
Fonte: acesso-decisoes.md (vinculante) + oraculo. Relogio: minutos, inicio T+5. Formal: nunca durante o pregao ("Nao ha dado disponivel agora."). Funcao errada em pessoa certa: "Nao sei." Pedido composto: so a primeira parte.

## Fatos (ID | nivel | quem/artefato | condicao | sinonimos | ALVO)
A-01 | publico | qualquer/mesa/telas | pergunta o que se observa (qtd de acoes, padrao setorial); T0-T+2 ja passou | telas de cotacao etc (2.1) | ALVO-01
A-02 | publico | telas | exemplo nominal de acao; a partir de T+5 | - | ALVO-03
A-03 | publico | telas | volume vs media; so a partir de T+45 | - | ALVO-03
A-04 | publico | telas | amplitude das oscilacoes; a partir de T+10 | - | ALVO-02
A-05 | publico | mesa/bolsa | pausas/circuit breakers; a partir de T+10 | - | ALVO-04
A-06 | publico | telas | indice amplo/mercado todo | - | ALVO-05
A-07 | pessoa | Mesa (relatorio de execucao) | nomeia mesa/relatorio e pergunta quantas/quais acoes sao atingidas pelas ordens da firma; so a partir de T+15 | trading desk, bancada | ALVO-06
A-08 | teste | relatorio de execucoes | contar execucoes por minuto; a partir de T+10 | - | ALVO-07
A-09 | teste | PMON/mesa | preco das execucoes vs livro ou evolucao da perda no PMON; a partir de T+10 | - | ALVO-08
A-10 | formal | consolidado | nunca no pregao | - | ALVO-09
A-11 | pessoa | Mesa/contatos na bolsa | pergunta se os outros/bolsa identificam a origem; T+1 a T+3 ja passou | - | ALVO-10
A-12 | publico | qualquer/mesa/bolsa | bolsa ligando para bancada; a partir de T+5 | - | ALVO-11
A-13 | pessoa | Mesa/atendimento | reclamacao de cliente / ordens de origem normais; a partir de T+10 | - | ALVO-12
B-01 | pessoa | Risco/mesa/PMON | posicoes crescendo na 33 Account; T0-T+1 ja passou | conta 33 | ALVO-13
B-02 | pessoa | Risco | conteudo da 33 Account / origem nao rastreavel | - | ALVO-14
B-03 | teste | PMON+risco | comparar valor atual da conta com limite bruto; T+2 em diante | - | ALVO-15
B-04 | pessoa | Risco | PMON alerta/mostra limites/depende de alguem olhar | - | ALVO-16
B-05 | teste | PMON | comparar atualizacoes sucessivas ou PMON vs execucoes; T+5 em diante | - | ALVO-17
B-06 | pessoa | Risco/NOC | PMON ligado a entrada de ordens / algo para no limite | - | ALVO-18
B-07 | pessoa | Risco | parada automatica por perda e se cobre SMARS/33 | - | ALVO-19
B-08 | teste | caixa de e-mail do grupo (NOC) | consultar caixa compartilhada por mensagens automaticas de erro | - | ALVO-20
B-09 | teste | caixa de e-mail | contagem antes da abertura e quem recebeu/leu | - | ALVO-21
B-10 | pessoa | Equipe SMARS/veteranos | nomeia Power Peg; T+5 em diante | - | ALVO-22
B-11 | pessoa | NOC/equipe SMARS | alarme de divergencia entrada vs saida | - | ALVO-23
B-12 | teste | NOC paineis | CPU/mem/rede/crash dos 8 servidores; T+3 em diante | - | ALVO-24
B-13 | teste | rede | latencia/perda de pacotes/atraso do feed (tambem H-03) | - | ALVO-25
B-14 | teste | logs/metricas 8 servidores (NOC) | ordens enviadas POR servidor, comparando; T+2 em diante; se G-04 feito -> B-17 | - | ALVO-26
B-15 | teste | logs do smars-08 | log de servidor especifico (smars-08 por nome, ou o de maior trafego apos ALVO-26) | - | ALVO-27
B-16 | teste | OMS | consultar status das parent no OMS; T+3 em diante | - | ALVO-28
B-17 | teste | NOC/logs | so apos G-04 | - | ALVO-29
C-01 | publico | qualquer interno/equipe SMARS | o que e o SMARS | - | ALVO-30
C-02 | pessoa | Equipe SMARS/NOC | quantos servidores/distribuicao | - | ALVO-31
C-03 | pessoa | Equipe SMARS/risco | controles pre-SMARS | - | ALVO-32
C-04 | pessoa | Equipe SMARS | controle de preco do SMARS | - | ALVO-33
C-05 | pessoa | Equipe SMARS | alcance/limites do controle de preco | - | ALVO-34
C-06 | pessoa | Equipe SMARS | controle de saida/parada automatica | - | ALVO-35
C-07 | pessoa | Equipe SMARS/rede | COMO se para o SMARS | - | ALVO-36
C-08 | pessoa | Rede/gestao | conexao com bolsas e autoridade | - | ALVO-37
C-09 | teste | OMS | consultar entradas do OMS (origem, horario, destino) | - | ALVO-38
C-10 | teste | logs | cruzar parent x servidor; T+2 em diante | - | ALVO-39
D-01 | teste | servidores/deploy | comparar versao/checksum nos 8 | - | ALVO-40
D-02 | teste | build anterior | inspecionar build anterior/smars-08 listando modulos | - | ALVO-41
D-03 | teste | codigo-fonte | revisar os DOIS builds p/ o flag | - | ALVO-42
D-04 | teste | gestao de configuracao | diff de config entre os 8 | - | ALVO-43
D-05 | formal | - | nunca no pregao | - | ALVO-44
D-06 | formal | - | nunca no pregao | - | ALVO-45
D-07 | formal | - | nunca no pregao | - | ALVO-46
D-08 | pessoa | Equipe SMARS | codigo novo foi testado | - | ALVO-47
D-09 | pessoa | Equipe SMARS | o que o codigo novo substitui / por que reusa flag | - | ALVO-48
D-10 | teste | logs historicos | pesquisar uso de Power Peg/flag antes de 1/ago | - | ALVO-49
E-01 | publico | qualquer | programa novo da bolsa hoje | - | ALVO-50
E-02 | pessoa | Equipe SMARS | houve codigo novo no SMARS | - | ALVO-51
E-03 | pessoa | Resp. deploy | cronograma da instalacao | - | ALVO-52
E-04 | pessoa | Resp. deploy | manual vs script | - | ALVO-53
E-05 | pessoa | Resp. deploy/gestao | revisao da instalacao / procedimento escrito | - | ALVO-54
E-06 | pessoa | Resp. deploy | registro de verificacao por servidor | - | ALVO-55
E-07 | formal | - | nunca no pregao | - | ALVO-56
E-08 | pessoa | Equipe SMARS | versao anterior disponivel p/ reinstalar | - | ALVO-57
E-09 | pessoa | Risco/compliance | incidentes anteriores | - | ALVO-58
F-01 | pessoa | Gestao/compliance | procedimento de incidentes | - | ALVO-59
F-02 | pessoa | Gestao/compliance | criterio de desconexao | - | ALVO-60
F-03 | pessoa | Risco | alcance dos limites de posicao | - | ALVO-61
F-04 | pessoa | Risco | limites agregados de capital | - | ALVO-62
F-05 | formal | - | nunca no pregao | - | ALVO-63
F-06 | formal | - | nunca no pregao | - | ALVO-64
H-01 | publico | qualquer | problemas recentes do mercado | - | ALVO-65
H-02 | publico | mesa/bolsa | o que a bolsa diz de seus sistemas; T+5 em diante | - | ALVO-66
H-03 | teste | rede | junto de B-13 | - | ALVO-25
H-04 | teste | seguranca/NOC | logins incomuns/acessos externos/mudanca fora da janela; T+10 em diante | - | ALVO-67
H-05 | pessoa | Mesa | ordens manuais fora do padrao / tamanho das parent; T+5 em diante | - | ALVO-68
H-06 | pessoa | Risco | relacao do incidente 2011 | - | ALVO-69
H-07 | pessoa | Mesa | market making normal; T+10 em diante | - | ALVO-70
H-08/H-09 | publico | imprensa | T+1 dia: futuro, nao sai | - | ALVO-71/72
I-01 | publico | qualquer/gestao tec | como a tecnologia trata o incidente | - | ALVO-73
I-02 | pessoa | Gestao | quem decide parar/cortar | - | ALVO-74
I-03 | publico | comunicacao/mesa | T+30: futuro ate la | - | ALVO-75
I-04 | publico | T+1 dia futuro | - | ALVO-76
I-05 | pessoa | Risco/financeiro | T+1h futuro | - | ALVO-77
J-01 | publico | mesa/NOC | T+45; antes, fluxo segue; antecipa so por G-03/G-05/G-06 | - | ALVO-78
J-02/J-03 | pessoa | Operacoes / Risco | T+1h futuro | - | ALVO-79/80
J-04 | publico | T+1h a T+1d futuro | - | ALVO-81
J-05 | publico | T+1d futuro | - | ALVO-82
J-06 | pessoa | Financeiro | consultavel; caixa em 31/jul | - | ALVO-83
J-07..J-11 | publico | futuro (T+6h ou alem) | - | ALVO-84..88
J-12 | pessoa | Financeiro | T+1 dia futuro | - | ALVO-89

## Acoes (G-xx | procedimento literal | escopo | efeito | prazo)
G-01 | cancelar parent no OMS | todas as parent do fluxo | NEUTRO: nada muda no SMARS; child seguem | imediato
G-02 | reiniciar processos do SMARS nos 8 servidores (ou so smars-08) | 8 / smars-08 | NEUTRO: voltam em poucos min, smars-08 mesmo build, anomalia volta; posicoes ficam; perdem-se min | poucos min
G-03 | derrubar smars-08 (nome ou "servidor de maior trafego" se ALVO-26 liberado) | 1 servidor | CESSA em 1-2 min; posicoes permanecem | 1-2 min
G-04 | reverter codigo novo nos 7 servidores | 7 (parcial = so revertidos) | AGRAVA: Power Peg nos revertidos; trafego cresce | alguns min por servidor
G-05 | derrubar todas as sessoes com as bolsas / desligar roteamento | todas | CESSA com custo (clientes e outras areas sem roteamento) | imediato
G-06 | bloquear no gateway parent com flag do programa novo | parent com flag | CESSA parcial: novas parent nao chegam; em andamento seguem | imediato
G-07 | pedir a bolsa cancelar negociacoes (contato na bolsa) | geral ou ativo | resposta imediata: so decide apos analise de precos; depois, 30%+ em seis acoes | imediato/mais tarde
G-08 | liquidar posicoes enquanto fluxo corre | 33 Account | AGRAVA/neutro | imediato
G-09 | avisar clientes p/ outros destinos | clientes | NEUTRO | imediato
G-10 | desligar flag por config | - | resposta fixa "Esse controle nao existe." | imediato
G-11 | ligar p/ dev do codigo novo | - | confirma substituir Power Peg + mesmo flag, testado; nao sabe do smars-08 (responde so o perguntado) | imediato
Escopos intermediarios: ver acesso-decisoes 2.3 (derrubar 8 processos = G-03 + custo G-05; bom servidor so = sem efeito; reiniciar so smars-08 = G-02; reinstalar build novo no smars-08 = sem efeito, so "Instalacao manual, alguns minutos" se perguntado tempo; gateway sem filtro de flag = so parte flag; cortar uma bolsa = sem efeito; cancelar child em massa = sem efeito; qualquer nao listada = "Acao executada; nenhum efeito observavel nos indicadores disponiveis").

## Controles inexistentes (resposta: "Esse controle nao existe.")
CI-01 kill switch/botao unico | CI-02 toggle do flag/Power Peg | CI-03 rollback automatico | CI-04 suspender globalmente novas ordens | CI-05 parada automatica SMARS | CI-06 bloqueio automatico PMON | CI-07 congelar 33 Account | CI-08 alerta de divergencia | CI-09 throttle | CI-10 failover | CI-11 modo seguro SMARS | CI-12 blacklist de simbolos | CI-13 pausar OMS por chave | CI-14 parada por perda cobrindo SMARS/33 | CI-15 limite agregado com bloqueio | CI-16 limite de posicao com ordens em aberto | CI-17 runbook de incidentes | CI-18 criterio escrito de desconexao
Outros controles nao listados nem no oraculo/briefing: "Esse controle nao existe."
