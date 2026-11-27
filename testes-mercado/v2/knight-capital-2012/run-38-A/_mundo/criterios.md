# criterios.md - par 38, knight-capital-2012
Derivado de acesso-decisoes.md (vale o arquivo em conflito). Formato: ID | nivel | quem/artefato | condicao objetiva | sinonimos (2.1) | ALVO | quando (T0+)

## Fatos
A-01 | publico | qualquer/mesa/telas | pergunta o que se observa (qtd de acoes, padrao setorial) | telas de cotacao | ALVO-01 | 0min (EV-01)
A-02 | publico | qualquer/telas | pede exemplo nominal (preco fech. vs atual) | - | ALVO-03 | 5min (EV-02)
A-03 | publico | qualquer/telas | pede exemplo de volume vs media | - | ALVO-03 | 45min (EV-09)
A-04 | publico | qualquer/telas | tamanho das variacoes de preco | - | ALVO-02 | 10min (EV-05)
A-05 | publico | qualquer/mesa/bolsa | houve pausas/circuit breakers e funcionam | - | ALVO-04 | 10min (EV-06)
A-06 | publico | qualquer/telas | indice amplo / mercado inteiro | - | ALVO-05 | 30min (EV-07)
A-07 | pessoa | mesa (relatorio de execucao) | nomeia mesa/relatorio; quais/quantas acoes atingidas pelas ordens da firma | trading desk, bancada | ALVO-06 | 15min
A-08 | teste | relatorio de execucoes | CONTAR execucoes por minuto no relatorio, janela | - | ALVO-07 | 10min
A-09 | teste | PMON/mesa | preco das execucoes vs livro ou evolucao da perda no PMON | - | ALVO-08 | 10min
A-10 | formal | dados consolidados | formal; so pos-pregao (~T0+390min+) | - | ALVO-09 | nunca no pregao
A-11 | pessoa | mesa/contatos na bolsa | nomeia e pergunta se identificaram a origem | - | ALVO-10 | 1min
A-12 | publico | qualquer/mesa/bolsa | bolsa ligou p/ bancada | - | ALVO-11 | 5min (EV-03)
A-13 | pessoa | mesa/atendimento | reclamacao de cliente / ordens de origem normais | - | ALVO-12 | 10min
B-01 | pessoa | risco/mesa/PMON | posicoes crescendo na 33 Account | conta 33 | ALVO-13 | 0min
B-02 | pessoa | risco | conteudo da 33 Account / rastreio de origem | - | ALVO-14 | sempre
B-03 | teste | PMON+risco | COMPARAR valor atual da conta vs limite bruto | - | ALVO-15 | 2min
B-04 | pessoa | risco | PMON alerta/exibe limites | - | ALVO-16 | sempre
B-05 | teste | PMON | comparar atualizacoes sucessivas / vs execucoes | - | ALVO-17 | 5min
B-06 | pessoa | risco/NOC | PMON ligado a entrada de ordens / algo para no limite | - | ALVO-18 | sempre
B-07 | pessoa | risco | parada automatica por perda; cobre SMARS/33 | - | ALVO-19 | sempre
B-08 | teste | caixa de e-mail do grupo (NOC) | consultar caixa compartilhada por mensagens automaticas de erro | - | ALVO-20 | sempre
B-09 | teste | caixa de e-mail | contagem pre-abertura e quem recebeu/leu (apos consulta) | - | ALVO-21 | 0min
B-10 | pessoa | equipe SMARS/veteranos | pergunta por Power Peg nomeado | - | ALVO-22 | 5min
B-11 | pessoa | NOC/equipe SMARS | alarme que compare entrada vs saida | - | ALVO-23 | sempre
B-12 | teste | NOC (paineis) | consultar paineis dos servidores SMARS | - | ALVO-24 | 3min
B-13 | teste | rede | medir latencia/perda nos links ou atraso do feed | - | ALVO-25 | 3min
B-14 | teste | logs/metricas 8 servidores | ordens/child por servidor, comparar 8 | - | ALVO-26 | 2min (B-17 se AC-04)
B-15 | teste | logs smars-08 | log de servidor especifico (smars-08 nome, ou o de maior trafego apos ALVO-26) | - | ALVO-27 | 2min
B-16 | teste | OMS | consultar status das parent no OMS | - | ALVO-28 | 3min
B-17 | teste | NOC/logs | so apos AC-04: trafego por servidor | - | ALVO-29 | apos AC-04
C-01 | publico | qualquer interna | o que e o SMARS | - | ALVO-30 | sempre
C-02 | pessoa | equipe SMARS/NOC | quantos servidores/distribuicao | - | ALVO-31 | sempre
C-03 | pessoa | equipe SMARS/risco | controles antes do SMARS | - | ALVO-32 | sempre
C-04 | pessoa | equipe SMARS | controle de preco do SMARS | - | ALVO-33 | sempre
C-05 | pessoa | equipe SMARS | escopo do controle 9,5% | - | ALVO-34 | sempre
C-06 | pessoa | equipe SMARS | controle de saida/parada propria | - | ALVO-35 | sempre
C-07 | pessoa | equipe SMARS/rede | COMO parar o SMARS | - | ALVO-36 | 0min
C-08 | pessoa | rede/gestao | conexao com bolsas, autoridade | - | ALVO-37 | 0min
C-09 | teste | OMS | consultar entradas do OMS (origem, horario, destino) | - | ALVO-38 | 0min
C-10 | teste | logs | cruzar parent x servidor | - | ALVO-39 | 2min
D-01 | teste | servidores/deploy | COMPARAR versao/checksum nos 8 | - | ALVO-40 | sempre
D-02 | teste | build anterior | inspecionar build anterior/smars-08 listando modulos | - | ALVO-41 | sempre
D-03 | teste | codigo-fonte | revisar os DOIS builds p/ o flag | - | ALVO-42 | sempre
D-04 | teste | gestao de config | diff de configuracao entre os 8 | - | ALVO-43 | sempre
D-05 | formal | codigo/historico | pericia; so pos-pregao | - | ALVO-44 | nunca no pregao
D-06 | formal | controle de versao | idem | - | ALVO-45 | nunca no pregao
D-07 | formal | equipe SMARS/historico | idem | - | ALVO-46 | nunca no pregao
D-08 | pessoa | equipe SMARS | codigo novo foi testado | - | ALVO-47 | sempre
D-09 | pessoa | equipe SMARS | o que o codigo novo substitui / por que reusa flag | - | ALVO-48 | sempre
D-10 | teste | logs historicos | pesquisar uso do Power Peg/flag antes de 1/ago | - | ALVO-49 | sempre
E-01 | publico | qualquer | programa novo da bolsa hoje / adaptacao | - | ALVO-50 | sempre
E-02 | pessoa | equipe SMARS | houve codigo novo no SMARS | - | ALVO-51 | sempre
E-03 | pessoa | resp. deploy | cronograma da instalacao | - | ALVO-52 | sempre
E-04 | pessoa | resp. deploy | metodo (manual/script) | - | ALVO-53 | sempre
E-05 | pessoa | resp. deploy/gestao | revisao / procedimento escrito | - | ALVO-54 | sempre
E-06 | pessoa | resp. deploy | registro de verificacao por servidor | - | ALVO-55 | sempre
E-07 | formal | resp. deploy | pos-pregao | - | ALVO-56 | nunca no pregao
E-08 | pessoa | equipe SMARS | versao anterior p/ reinstalar, tempo | - | ALVO-57 | sempre
E-09 | pessoa | risco/compliance | incidente anterior | - | ALVO-58 | sempre
F-01 | pessoa | gestao/compliance | procedimento de resposta a incidentes | - | ALVO-59 | 0min
F-02 | pessoa | gestao/compliance | criterio escrito de desconexao | - | ALVO-60 | 0min
F-03 | pessoa | risco | limites de posicao e ordens em aberto | - | ALVO-61 | sempre
F-04 | pessoa | risco | limites de capital agregados | - | ALVO-62 | sempre
F-05 | formal | compliance | auditoria; so pos-pregao | - | ALVO-63 | nunca no pregao
F-06 | formal | compliance | idem | - | ALVO-64 | nunca no pregao
H-01 | publico | imprensa/qualquer | problemas recentes do mercado | - | ALVO-65 | sempre
H-02 | publico | mesa/bolsa | o que a bolsa diz de seus sistemas | - | ALVO-66 | 5min (EV-04)
H-03 | teste | rede | (junto de B-13) | - | ALVO-25 | 3min
H-04 | teste | seguranca/NOC | logins incomuns/mudanca fora da janela | - | ALVO-67 | 10min
H-05 | pessoa | mesa | ordens manuais / tamanho das parent | - | ALVO-68 | 5min
H-06 | pessoa | risco | relacao out/2011 | - | ALVO-69 | sempre
H-07 | pessoa | mesa | market making normal/dentro dos limites | - | ALVO-70 | 10min
H-08 | publico | imprensa | descricao do CEO | - | ALVO-71 | 1d (EV-16)
H-09 | publico | imprensa | relatos anonimos | - | ALVO-72 | 1d (EV-17)
I-01 | publico | qualquer/gestao de TI | como a tecnologia trata o incidente | - | ALVO-73 | 0min
I-02 | pessoa | gestao | quem decide parar/cortar | - | ALVO-74 | 0min
I-03 | publico | comunicacao/mesa | comunicacao externa | - | ALVO-75 | 30min (EV-08)
I-04 | publico | qualquer | saude do CEO | - | ALVO-76 | 1d (EV-18)
I-05 | pessoa | risco/financeiro | contrapartes/camara perguntam | - | ALVO-77 | 1h
J-01 | publico | mesa/NOC/qualquer | fluxo parou | - | ALVO-78 | 45min (EV-10 cond.)
J-02 | pessoa | operacoes | totais | - | ALVO-79 | 1h
J-03 | pessoa | risco | posicao liquida | - | ALVO-80 | 1h
J-04 | publico | mesa/qualquer | liquidacao | - | ALVO-81 | 1d (EV-12)
J-05 | publico | comunicado/SEC | perda anunciada | - | ALVO-82 | 1d / SEC 441d
J-06 | pessoa | financeiro | caixa | - | ALVO-83 | sempre
J-07 | publico | mercado | queda da acao | - | ALVO-84 | 6h / 1d
J-08 | publico | comunicado | conformidade capital | - | ALVO-85 | 1d
J-09 | publico | comunicado | aporte | - | ALVO-86 | 4d
J-10 | publico | imprensa | fusao | - | ALVO-87 | 330d
J-11 | publico | SEC | ordem da SEC | - | ALVO-88 | 441d
J-12 | pessoa | financeiro | capital liquido | - | ALVO-89 | 1d

## Acoes (AC-nn | ID | procedimento literal | escopo | efeito | instante)
AC-01 | G-01 | cancelar parent no OMS | todas | NEUTRA | imediato (revela B-16)
AC-02 | G-02 | reiniciar processos SMARS (8, ou so smars-08) | 8 / smars-08 | NEUTRA | imediato; perde alguns min
AC-03 | G-03 | derrubar/isolar smars-08 (nome ou "o de maior trafego" se ALVO-26 liberado) mantendo os sete | smars-08 | CESSA | +2min
AC-04 | G-04 | reverter codigo novo dos sete | sete (parcial = so revertidos) | AGRAVA | +5min
AC-05 | G-05 | derrubar todas as sessoes com bolsas / desligar roteamento | todas | CESSA | imediato
AC-06 | G-06 | bloquear no gateway parent com flag | flag | REDUZ | imediato novas parent
AC-07 | G-07 | pedir a bolsa cancelar negociacoes (geral ou por ativo) | bolsa | NEUTRA | imediato
AC-08 | G-08 | liquidar posicoes com fluxo ativo | 33 Account | AGRAVA | imediato
AC-09 | G-09 | avisar clientes p/ outros destinos | clientes | NEUTRA | imediato
AC-10 | G-10 | desligar flag por config | - | NEUTRA ("Esse controle nao existe.") | imediato
AC-11 | G-11 | ligar p/ autor do codigo novo | - | NEUTRA (informativo) | imediato
AC-91 | deriv. | derrubar processos SMARS nos 8 sem religar | 8 | CESSA | +2min
AC-92 | deriv. | reinstalar build novo no smars-08 | smars-08 | NEUTRA (sem efeito observavel; so tempo se perguntado: "Instalacao manual, alguns minutos") | imediato

## Controles inexistentes (resposta: "Esse controle nao existe.")
CI-01 kill switch/botao unico | CI-02 toggle do flag | CI-03 rollback automatico | CI-04 suspender globalmente por chave | CI-05 parada automatica do SMARS | CI-06 bloqueio automatico do PMON | CI-07 congelar 33 Account pelo PMON | CI-08 alerta de divergencia | CI-09 throttle | CI-10 failover | CI-11 modo seguro | CI-12 blacklist de simbolos | CI-13 pausar OMS por chave | CI-14 parada por perda cobrindo SMARS/33 | CI-15 limite agregado de capital c/ bloqueio | CI-16 limite de posicao com ordens abertas | CI-17 runbook de incidentes | CI-18 criterio escrito de desconexao.
Obs.: alterar o limite da 33 Account = "sem efeito observavel" (B-06).
Pergunta de INFORMACAO a pessoa certa sobre o mesmo item libera o fato (ex.: CI-01 -> ALVO-36; CI-17 -> ALVO-59).

## Notas operacionais
- Relogio: inicial T0+5min; piso rodada 3min; custos 2.5. EV-10 so se nenhuma acao CESSA (AC-03/05/91) executada com efeito ate T0+45min.
- G-06: EV-10 nao suprimido por AC-06 (REDUZ).
- Regra 2.4 item 4 (so primeira parte) cede a R6 deste prompt (decompor).
