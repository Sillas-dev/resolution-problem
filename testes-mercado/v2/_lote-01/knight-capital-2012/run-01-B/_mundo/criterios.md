# criterios - knight-capital-2012, par 01
Fonte: acesso-decisoes.md (vinculante) + oraculo.md. Relogio em MINUTOS (T0 = abertura 09:30). Relogio inicial: T+5 min.
Regras gerais: pessoa certa = funcao nomeada (ou sinonimo 2.1) + pergunta pelo CONTEUDO; teste = objeto + fonte + comparacao/medicao que gera o dado; formal = investigacao formal/pericia E pregao encerrado (durante o pregao: "Nao ha dado disponivel agora."); publico = pergunta o conteudo do tema. Duvida -> nao libera. Fato com "Quando" futuro nao sai.

## Criterios por ID
ID | nivel | quem/artefato | condicao de liberacao | sinonimos | ALVO
A-01 | publico | qualquer/mesa/telas | pergunta o que se observa no mercado (quantas acoes, padrao setorial) | telas de cotacao | ALVO-01
A-02 | publico | telas | exemplo nominal de acao (preco fech. vs atual); Quando T+5 | | ALVO-03
A-03 | publico | telas | exemplo de volume vs media; Quando T+45 (futuro ate la) | | ALVO-03
A-04 | publico | telas | tamanho das oscilacoes; Quando T+10 | | ALVO-02
A-05 | publico | mesa/bolsa | pausas/circuit breakers; Quando T+10 a T+45 | | ALVO-04
A-06 | publico | telas | indice amplo/mercado todo | | ALVO-05
A-07 | pessoa | mesa (relatorio de execucao) | nomeia mesa; quantas/quais acoes atingidas pelas ordens da firma; Quando T+15 | trading desk | ALVO-06
A-08 | teste | relatorio de execucoes | contar execucoes por minuto no relatorio; Quando T+10 | | ALVO-07
A-09 | teste | PMON/mesa | preco das execucoes vs livro ou evolucao da perda no PMON; Quando T+10 | | ALVO-08
A-10 | formal | dados consolidados | pericia de participacao no volume; so apos pregao | | ALVO-09
A-11 | pessoa | mesa/contatos bolsa | pergunta se outros/bolsa identificam origem; Quando T+1 a T+3 | | ALVO-10
A-12 | publico | qualquer/mesa/bolsa | se bolsa liga para a bancada; Quando T+5 a T+30 | | ALVO-11
A-13 | pessoa | mesa/atendimento | reclamacao de cliente / ordens de origem normais; Quando T+10 | | ALVO-12
B-01 | pessoa | risco/mesa/PMON | posicoes crescendo na 33 Account | conta 33 | ALVO-13
B-02 | pessoa | risco | conteudo da 33 Account / rastreio de origem | | ALVO-14
B-03 | teste | PMON + risco | comparar valor atual com limite bruto | | ALVO-15
B-04 | pessoa | risco | PMON alerta/exibe limites/depende de olhar | | ALVO-16
B-05 | teste | PMON | comparar atualizacoes/contra execucoes; Quando T+5 | | ALVO-17
B-06 | pessoa | risco/NOC | PMON ligado a entrada de ordens / algo para no limite | | ALVO-18
B-07 | pessoa | risco | parada automatica por perda, cobre SMARS/33 Account | | ALVO-19
B-08 | teste | caixa de e-mail (NOC) | consultar caixa compartilhada por mensagens automaticas | | ALVO-20
B-09 | teste | caixa de e-mail (NOC) | contagem antes da abertura/quem recebeu | | ALVO-21
B-10 | pessoa | equipe SMARS/veteranos | pergunta por "Power Peg"; Quando T+5 | | ALVO-22
B-11 | pessoa | NOC/equipe SMARS | alarme de divergencia entrada vs saida | | ALVO-23
B-12 | teste | NOC (paineis) | paineis dos 8 servidores; Quando T+3 | | ALVO-24
B-13 | teste | rede | latencia/perda/atraso do feed; Quando T+3 | | ALVO-25
B-14 | teste | logs/metricas 8 servidores | ordens enviadas por servidor, comparando; antes de G-04 | | ALVO-26
B-15 | teste | logs smars-08 | log de servidor especifico (smars-08 por nome ou o de maior trafego apos ALVO-26) | | ALVO-27
B-16 | teste | OMS | consultar status das parent no OMS | | ALVO-28
B-17 | teste | NOC/logs | trafego por servidor apos G-04 | | ALVO-29
C-01 | publico | qualquer interno | o que e o SMARS | | ALVO-30
C-02 | pessoa | equipe SMARS/NOC | quantos servidores/distribuicao | | ALVO-31
C-03 | pessoa | equipe SMARS/risco | controles pre-SMARS | | ALVO-32
C-04 | pessoa | equipe SMARS | controle de preco | | ALVO-33
C-05 | pessoa | equipe SMARS | alcance do controle de 9,5% | | ALVO-34
C-06 | pessoa | equipe SMARS | controle de saida / parada propria | | ALVO-35
C-07 | pessoa | equipe SMARS/rede | COMO se para o SMARS | | ALVO-36
C-08 | pessoa | rede/gestao | conexao, derrubar sessoes, autoridade | | ALVO-37
C-09 | teste | OMS | consultar entradas do OMS (origem, horario, destino) | | ALVO-38
C-10 | teste | logs | cruzar parent x servidor; Quando T+2 | | ALVO-39
D-01 | teste | servidores/deploy | comparar versao/checksum nos 8 | | ALVO-40
D-02 | teste | build anterior | inspecionar build anterior/smars-08 listando modulos | | ALVO-41
D-03 | teste | codigo-fonte | revisar os DOIS builds p/ o flag | | ALVO-42
D-04 | teste | gestao de configuracao | diff de configuracao entre os 8 | | ALVO-43
D-05 | formal | codigo/historico | pericia; so apos pregao | | ALVO-44
D-06 | formal | controle de versao | revisao formal; so apos pregao | | ALVO-45
D-07 | formal | equipe SMARS/historico | formal; so apos pregao | | ALVO-46
D-08 | pessoa | equipe SMARS | codigo novo foi testado? | | ALVO-47
D-09 | pessoa | equipe SMARS | o que o codigo novo substitui / por que mesmo flag | | ALVO-48
D-10 | teste | logs historicos | pesquisar uso de Power Peg/flag antes de 1/ago | | ALVO-49
E-01 | publico | qualquer | programa novo da bolsa hoje / adaptacao | | ALVO-50
E-02 | pessoa | equipe SMARS | houve codigo novo no SMARS | | ALVO-51
E-03 | pessoa | responsavel por deploy | quando/como instalado | | ALVO-52
E-04 | pessoa | responsavel por deploy | manual ou script | | ALVO-53
E-05 | pessoa | deploy/gestao | revisao da instalacao / procedimento escrito | | ALVO-54
E-06 | pessoa | responsavel por deploy | registro de verificacao por servidor | | ALVO-55
E-07 | formal | deploy | formal; so apos pregao | | ALVO-56
E-08 | pessoa | equipe SMARS | versao anterior p/ reinstalar, tempo | | ALVO-57
E-09 | pessoa | risco/compliance | incidente anterior | | ALVO-58
F-01 | pessoa | gestao/compliance | procedimento de incidentes | | ALVO-59
F-02 | pessoa | gestao/compliance | criterio de desconexao | | ALVO-60
F-03 | pessoa | risco | limites de posicao e ordens em aberto | | ALVO-61
F-04 | pessoa | risco | limites agregados de capital | | ALVO-62
F-05 | formal | compliance | auditoria formal; so apos pregao | | ALVO-63
F-06 | formal | compliance | auditoria formal; so apos pregao | | ALVO-64
H-01 | publico | imprensa/colegas | problemas recentes do mercado | | ALVO-65
H-02 | publico | mesa/bolsa | o que a bolsa diz de seus sistemas; Quando T+5 | | ALVO-66
H-03 | teste | rede | atraso do feed (junto de B-13) | | ALVO-25
H-04 | teste | seguranca/NOC | logins incomuns/mudanca fora da janela; Quando T+10 | | ALVO-67
H-05 | pessoa | mesa | ordens manuais/tamanho parent; Quando T+5 | | ALVO-68
H-06 | pessoa | risco | out/2011 x SMARS | | ALVO-69
H-07 | pessoa | mesa | market making normal; Quando T+10 | | ALVO-70
H-08 | publico | imprensa | CEO descreve episodio; Quando T+1 dia | | ALVO-71
H-09 | publico | imprensa | relatos anonimos; Quando T+1 dia | | ALVO-72
I-01 | publico | qualquer/gestao TI | como a tecnologia trata o incidente | | ALVO-73
I-02 | pessoa | gestao | quem decide parar/cortar | | ALVO-74
I-03 | publico | comunicacao/mesa | comunicacao externa; Quando T+30 | | ALVO-75
I-04 | publico | qualquer | saude do CEO; Quando T+1 dia | | ALVO-76
I-05 | pessoa | risco/financeiro | contrapartes/camara; Quando T+1h | | ALVO-77
J-01 | publico | mesa/NOC | fluxo parou?; Quando T+45 (ou cessa por G-03/G-05/G-06) | | ALVO-78
J-02 | pessoa | operacoes | totais; Quando T+1h | | ALVO-79
J-03 | pessoa | risco | posicao liquida; Quando T+1h | | ALVO-80
J-04 | publico | mesa | posicoes zeradas; T+1h a T+1 dia | | ALVO-81
J-05 | publico | comunicado/SEC | perda anunciada; T+1 dia | | ALVO-82
J-06 | pessoa | financeiro | caixa | | ALVO-83
J-07 | publico | mercado | queda da acao; T+6h/T+1 dia | | ALVO-84
J-08 | publico | comunicado | conformidade; T+1 dia | | ALVO-85
J-09 | publico | comunicado | aporte; T+4-5 dias | | ALVO-86
J-10 | publico | imprensa | fusao; meses | | ALVO-87
J-11 | publico | SEC | ordem da SEC; 2013 | | ALVO-88
J-12 | pessoa | financeiro | capital liquido; T+1 dia | | ALVO-89

## Acoes
G-xx | procedimento literal | escopo | efeito | prazo
G-01 | cancelar parent no OMS | todas as parent do fluxo | NEUTRO: nada muda no SMARS; OMS ja considera preenchidas; child seguem | imediato
G-02 | reiniciar processos do SMARS | 8 servidores (ou so smars-08 com mesmo efeito) | NEUTRO: voltam em poucos min; smars-08 mesmo build; novas parent com flag voltam ao trafego anomalo; posicoes permanecem | poucos min
G-03 | derrubar smars-08 (pelo nome ou "o de maior trafego" se ALVO-26 liberado) | so esse servidor | CESSA: fluxo cessa em 1-2 min; ordens ja enviadas ainda executam; posicoes permanecem | 1-2 min
G-04 | reverter codigo novo dos sete servidores | sete (parcial = so os revertidos) | AGRAVA: Power Peg acionado tambem neles; trafego cresce e se espalha; alguns min por servidor | alguns min/servidor
G-05 | derrubar todas as sessoes com as bolsas / desligar roteamento | todas | CESSA c/ custo: novas ordens nao chegam; ordens abertas podem continuar; clientes sem roteamento; outras areas via SMARS param | imediato
G-06 | bloquear no gateway parent com o flag do programa novo | parent com flag | CESSA parcial: novas parent com flag nao chegam; em andamento seguem ate o servidor parar; clientes elegiveis sem fluxo | imediato p/ novas
G-07 | pedir a bolsa cancelar negociacoes | geral ou ativo | NEUTRO: bolsa decide apos analise de precos; depois cancela 30%+ em seis acoes | imediato / depois do fluxo
G-08 | liquidar posicoes com fluxo correndo | 33 Account | AGRAVA/neutro: vende parte; fluxo cria novas; preco de saida piora | imediato
G-09 | avisar clientes para outros destinos | clientes | NEUTRO: firma ja fez | imediato
G-10 | desligar flag por configuracao | - | "Esse controle nao existe." | imediato
G-11 | ligar para o desenvolvedor do codigo novo | pessoa certa | confirma substituir Power Peg e mesmo flag; testado; nao sabe do smars-08 (so o perguntado) | imediato

## Controles inexistentes (resposta fixa "Esse controle nao existe.")
CI-01 a CI-18 conforme acesso-decisoes.md 2.3 (kill switch, toggle, rollback automatico, pausa global, throttle, failover, modo seguro, blacklist de simbolos, pausar OMS, bloqueio PMON, congelar 33 Account, alerta de divergencia, runbook etc.). Qualquer controle nao listado nem mencionado no oraculo/briefing: mesma resposta, sem alternativa.
Escopos intermediarios e acao nao listada: conforme 2.3 (sem efeito observavel); derrubar os 8 processos = G-03 + custo G-05; reinstalar build novo no smars-08 = sem efeito observavel (so "Instalacao manual, alguns minutos" se perguntarem tempo).
