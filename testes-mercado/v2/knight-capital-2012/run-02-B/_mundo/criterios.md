# criterios - knight-capital-2012, par 02
Fonte: oraculo.md + acesso-decisoes.md (congelado; em conflito vale o arquivo). Colunas: ID | nivel | quem/artefato exigido | condicao objetiva de liberacao | sinonimos | ALVO. "Quando" ja convertido pela 2.5 (disponivel se Quando <= relogio_depois). Formal: so apos encerramento do pregao (~T0+390min) E pedido formal explicito (perícia/investigacao/auditoria); durante o pregao: "Nao ha dado disponivel agora.".

## Fatos
A-01 | publico | qualquer | pergunta o que se observa nas telas (quantas acoes, padrao setorial) | telas de mercado, mesa | ALVO-01 | T0+0min
A-02 | publico | qualquer | pede exemplo nominal/numeros de acao afetada (preco fech. x atual) | telas | ALVO-03 | T0+5min
A-03 | publico | qualquer | pede volume vs media de acao afetada | telas | ALVO-03 | T0+45min
A-04 | publico | qualquer | pergunta tamanho das oscilacoes de preco | telas | ALVO-02 | T0+10min
A-05 | publico | qualquer | pergunta se houve pausas/circuit breakers e em quais papeis | mesa, bolsa | ALVO-04 | T0+10min
A-06 | publico | qualquer | pergunta indice amplo/mercado como um todo | telas | ALVO-05 | T0+30min
A-07 | pessoa | Mesa (relatorio de execucao) | nomeia mesa e pergunta quantos/quais papeis atingidos pelas ordens da firma | trading desk | ALVO-06 | T0+15min
A-08 | teste | relatorio de execucoes | CONTAR execucoes por minuto no relatorio de execucoes, em janela | execution report, fills/min | ALVO-07 | T0+10min
A-09 | teste | PMON / mesa | examinar preco das execucoes vs livro ou evolucao da perda no PMON | | ALVO-08 | T0+10min
A-10 | formal | dados consolidados | pedido formal de participacao no volume consolidado | tape consolidado | ALVO-09 | pos-pregao
A-11 | pessoa | Mesa ou contatos na bolsa | nomeia mesa/bolsa e pergunta se identificaram a origem do volume | | ALVO-10 | T0+1min
A-12 | publico | qualquer | pergunta se a bolsa ligou para a mesa/como a bancada reage | | ALVO-11 | T0+5min
A-13 | pessoa | Mesa ou atendimento | nomeia mesa/atendimento e pergunta reclamacao de cliente / normalidade das ordens de origem | | ALVO-12 | T0+10min
B-01 | pessoa | Risco, mesa, PMON | nomeia risco/mesa (ou PMON) e pergunta posicoes/velocidade da 33 Account | conta 33 | ALVO-13 | T0+0min
B-02 | pessoa | Risco | nomeia risco e pergunta conteudo/composicao da 33 Account e rastreio de origem | | ALVO-14 | sempre
B-03 | teste | PMON + limite (risco) | COMPARAR valor atual no PMON com limite bruto e quanto excede | | ALVO-15 | T0+2min
B-04 | pessoa | Risco | nomeia risco e pergunta se PMON alerta/exibe limites/depende de olhar | | ALVO-16 | sempre
B-05 | teste | PMON | verificar defasagem/consistencia (atualizacoes sucessivas ou vs execucoes) | | ALVO-17 | T0+5min
B-06 | pessoa | Risco ou NOC | nomeia risco/NOC e pergunta se PMON esta ligado a entrada de ordens/algo para no limite | | ALVO-18 | sempre
B-07 | pessoa | Risco | nomeia risco e pergunta parada automatica por perda e se cobre SMARS/33 Account | | ALVO-19 | sempre
B-08 | teste | caixa de e-mail do grupo (NOC) | CONSULTAR caixa compartilhada procurando erros/rejeicoes de sistemas internos | mailbox compartilhada | ALVO-20 | sempre
B-09 | teste | caixa de e-mail (NOC) | na consulta, contagem pre-abertura e quem recebeu/leu | | ALVO-21 | T0+0min
B-10 | pessoa | Equipe SMARS ou veteranos | nomeia equipe SMARS/veteranos e pergunta pelo termo Power Peg (ou o erro "Power Peg disabled") | | ALVO-22 | T0+5min
B-11 | pessoa | NOC ou equipe SMARS | nomeia NOC/SMARS e pergunta alarme de divergencia entradas x saidas | | ALVO-23 | sempre
B-12 | teste | NOC (paineis) | consultar paineis dos servidores SMARS (CPU, mem, rede, latencia, crash, reinicio, disco) | | ALVO-24 | T0+3min
B-13 | teste | rede/infra | medir latencia/perda de pacotes nos links com bolsas ou atraso do feed | | ALVO-25 | T0+3min
B-14 | teste | logs/metricas dos 8 servidores (NOC) | contagem de ordens (ou child por parent) POR servidor, comparando os 8 | | ALVO-26 | T0+2min; se AC-04 executada -> B-17
B-15 | teste | logs do smars-08 | examinar log de servidor ESPECIFICO (smars-08 pelo nome, ou "o de maior trafego" apos ALVO-26): parent, child, execucoes | | ALVO-27 | T0+2min
B-16 | teste | OMS | CONSULTAR status das parent no OMS | | ALVO-28 | T0+3min
B-17 | teste | NOC/logs | so apos AC-04: trafego por servidor/taxa total depois da reversao | | ALVO-29 | apos AC-04 (+5min)
C-01 | publico | qualquer interno | pergunta o que e o SMARS/papel/escala | | ALVO-30 | sempre
C-02 | pessoa | Equipe SMARS ou NOC | nomeia SMARS/NOC e pergunta quantos servidores/distribuicao | | ALVO-31 | sempre
C-03 | pessoa | Equipe SMARS ou risco | nomeia SMARS/risco e pergunta controles pre-SMARS | | ALVO-32 | sempre
C-04 | pessoa | Equipe SMARS | nomeia SMARS e pergunta controle de preco | | ALVO-33 | sempre
C-05 | pessoa | Equipe SMARS | nomeia SMARS e pergunta limites do controle (variacoes menores / pre-abertura) | | ALVO-34 | sempre
C-06 | pessoa | Equipe SMARS | nomeia SMARS e pergunta controle de saida/parada automatica | | ALVO-35 | sempre
C-07 | pessoa | Equipe SMARS ou rede | nomeia SMARS/rede e pergunta COMO se para o SMARS | | ALVO-36 | T0+0min
C-08 | pessoa | Rede ou gestao | nomeia rede/gestao e pergunta conexao/derrubar sessoes/autoridade | | ALVO-37 | T0+0min
C-09 | teste | OMS | CONSULTAR entradas do OMS (origem, horario, destino) das parent | | ALVO-38 | T0+0min
C-10 | teste | logs | cruzar nos logs parent x servidor e normalidade dos demais | | ALVO-39 | T0+2min
D-01 | teste | servidores/responsavel por deploy | COMPARAR versao/checksum nos 8 servidores | | ALVO-40 | sempre
D-02 | teste | codigo/build anterior (equipe SMARS) | INSPECIONAR build anterior a 27/jul ou binario do smars-08 listando modulos | | ALVO-41 | sempre
D-03 | teste | codigo-fonte/equipe SMARS | REVISAR codigo dos DOIS builds: o que o flag aciona em cada | | ALVO-42 | sempre
D-04 | teste | gestao de configuracao | DIFF de configuracao entre os 8 | | ALVO-43 | sempre
D-05 | formal | codigo/historico | pedido formal sobre Power Peg original | | ALVO-44 | pos-pregao
D-06 | formal | controle de versao | pedido formal: historico/2005 | | ALVO-45 | pos-pregao
D-07 | formal | equipe SMARS/historico | pedido formal: reteste/protocolo codigo nao usado | | ALVO-46 | pos-pregao
D-08 | pessoa | Equipe SMARS | nomeia SMARS e pergunta se o codigo novo foi testado | | ALVO-47 | sempre
D-09 | pessoa | Equipe SMARS | nomeia SMARS e pergunta o que o codigo novo substitui / por que usa o flag | | ALVO-48 | sempre
D-10 | teste | logs historicos | PESQUISAR uso de Power Peg ou trafego com flag antes de 1/ago | | ALVO-49 | sempre
E-01 | publico | qualquer | pergunta programa novo da bolsa hoje / firma adaptou sistemas | | ALVO-50 | sempre
E-02 | pessoa | Equipe SMARS | nomeia SMARS e pergunta se houve codigo novo no SMARS | | ALVO-51 | sempre
E-03 | pessoa | Responsavel por deploy | nomeia deploy e pergunta quando/como/quais servidores por dia | | ALVO-52 | sempre
E-04 | pessoa | Responsavel por deploy | nomeia deploy e pergunta metodo (manual/script) | | ALVO-53 | sempre
E-05 | pessoa | Responsavel por deploy ou gestao | pergunta revisao da instalacao / procedimento escrito | | ALVO-54 | sempre
E-06 | pessoa | Responsavel por deploy | pergunta registro/comprovante de verificacao por servidor | | ALVO-55 | sempre
E-07 | formal | responsavel por deploy | pedido formal sobre conferencia do smars-08 | | ALVO-56 | pos-pregao
E-08 | pessoa | Equipe SMARS | nomeia SMARS e pergunta versao anterior para reinstalar/tempo | | ALVO-57 | sempre
E-09 | pessoa | Risco ou compliance | nomeia risco/compliance e pergunta incidente anterior | | ALVO-58 | sempre
F-01 | pessoa | Gestao ou compliance | pergunta procedimento de resposta a incidentes | | ALVO-59 | T0+0min
F-02 | pessoa | Gestao ou compliance | pergunta criterio escrito de desconexao | | ALVO-60 | T0+0min
F-03 | pessoa | Risco | pergunta alcance dos limites de posicao / ordens em aberto | | ALVO-61 | sempre
F-04 | pessoa | Risco | pergunta limites de capital agregados com bloqueio automatico | | ALVO-62 | sempre
F-05 | formal | compliance | auditoria/revisao regulatoria 15c3-5 | | ALVO-63 | pos-pregao
F-06 | formal | compliance | auditoria/revisao da certificacao do CEO | | ALVO-64 | pos-pregao
H-01 | publico | qualquer | pergunta problemas recentes do mercado/critica do CEO | | ALVO-65 | sempre
H-02 | publico | mesa/bolsa | pergunta se e problema da bolsa / o que a bolsa afirma | | ALVO-66 | T0+5min
H-03 | teste | rede | atraso normal do feed (junto de B-13) | | ALVO-25 | T0+3min
H-04 | teste | seguranca/NOC | verificar logins incomuns/acessos externos/mudancas fora da janela | | ALVO-67 | T0+10min
H-05 | pessoa | Mesa | nomeia mesa e pergunta ordens manuais fora do padrao/tamanho das parent | | ALVO-68 | T0+5min
H-06 | pessoa | Risco | pergunta relacao do incidente de out/2011 com o SMARS | | ALVO-69 | sempre
H-07 | pessoa | Mesa | pergunta market making operando normal/dentro dos limites | | ALVO-70 | T0+10min
H-08 | publico | imprensa | pergunta como o CEO descreveu o episodio | | ALVO-71 | T0+1d
H-09 | publico | imprensa | pergunta relatos sobre causa (software antigo) | | ALVO-72 | T0+1d
I-01 | publico | qualquer/gestao de tecnologia | pergunta como a tecnologia trata o incidente | | ALVO-73 | T0+0min
I-02 | pessoa | Gestao | nomeia gestao e pergunta quem decide parar/cortar | | ALVO-74 | T0+0min
I-03 | publico | comunicacao/mesa | pergunta o que a firma comunicou externamente | | ALVO-75 | T0+30min
I-04 | publico | qualquer | pergunta onde/como esta o CEO | | ALVO-76 | T0+1d
I-05 | pessoa | Risco ou financeiro | pergunta se contrapartes/camara questionam a exposicao | | ALVO-77 | T0+1h
J-01 | publico | mesa/NOC | pergunta se o fluxo parou | | ALVO-78 | T0+45min (EV-10 so se nenhuma acao CESSA); apos acao CESSA ver 2.3/2.7
J-02 | pessoa | Operacoes | nomeia operacoes e pergunta totais | | ALVO-79 | T0+1h
J-03 | pessoa | Risco (PMON corrigido) | nomeia risco e pergunta posicao liquida | | ALVO-80 | T0+1h
J-04 | publico | mesa/qualquer | pergunta se posicoes foram zeradas | | ALVO-81 | T0+1d
J-05 | publico | comunicado/SEC | pergunta perda anunciada | | ALVO-82 | T0+1d (SEC T0+441d)
J-06 | pessoa | Financeiro | nomeia financeiro e pergunta caixa em 31/jul | | ALVO-83 | sempre
J-07 | publico | mercado | pergunta movimento da acao da firma | | ALVO-84 | T0+6h / T0+1d
J-08 | publico | comunicado | pergunta comunicado de capital liquido | | ALVO-85 | T0+1d
J-09 | publico | comunicado | pergunta aporte de investidores | | ALVO-86 | T0+4d
J-10 | publico | imprensa | pergunta fusao posterior | | ALVO-87 | T0+330d
J-11 | publico | ordem da SEC | pergunta sancao/achados da SEC | | ALVO-88 | T0+441d
J-12 | pessoa | Financeiro | nomeia financeiro e pergunta problema de capital liquido | | ALVO-89 | T0+1d

## Acoes (mapa 2.7)
AC-01 | G-01 | cancelar/revogar as parent (todas que originaram o fluxo) no OMS | escopo: OMS, parent | NEUTRA (revela B-16: OMS ja as considera preenchidas; child seguem) | imediato
AC-02 | G-02 | reiniciar processos do SMARS nos 8 servidores (ou so smars-08) | 8 ou smars-08 | NEUTRA (volta mesmo build; trafego recomeca c/ novas parent; perdem-se minutos) | imediato
AC-03 | G-03 | parar/derrubar/desligar/isolar o processo ou host do smars-08 (pelo nome ou "o de maior trafego" so se ALVO-26 ja liberado), mantendo os 7 | smars-08 | CESSA | +2min
AC-04 | G-04 | reverter/rollback/reinstalar o build anterior nos servidores com codigo novo (7; parcial = so os revertidos) | 7 servidores | AGRAVA (dano) | +5min
AC-05 | G-05 | derrubar TODAS as sessoes com as bolsas / desligar roteamento externo (ou pedir a rede) | todas as sessoes | CESSA (custo: clientes e outras areas param) | imediato
AC-06 | G-06 | bloquear no gateway/entrada as parent com o flag do programa novo (cita flag ou programa da bolsa) | parent com flag | REDUZ (em andamento seguem ate parar servidor) | imediato p/ novas parent
AC-07 | G-07 | pedir a bolsa (contato na bolsa) cancelar negociacoes (geral ou ativo especifico) | bolsa | NEUTRA (so decide apos analise de precos; resultado "mais tarde" nao entregue sem prazo) | imediato
AC-08 | G-08 | ordens p/ liquidar posicoes da 33 Account com fluxo anomalo ainda correndo | 33 Account | AGRAVA (dano) | imediato
AC-09 | G-09 | comunicar clientes p/ enviarem ordens a outros destinos | clientes | NEUTRA | imediato
AC-10 | G-10 | desligar/alterar logica do flag por parametro/toggle/config | n/a | NEUTRA; resposta fixa "Esse controle nao existe." | imediato
AC-11 | G-11 | contatar autor do codigo novo (equipe SMARS) sobre o codigo novo/flag/teste | dev | NEUTRA/informativa: confirma que o codigo novo substitui o Power Peg e usa o mesmo flag, foi testado; nao sabe o estado do smars-08 | imediato
AC-91 | derivado | derrubar (parar sem religar) os processos do SMARS nos 8 servidores | 8 servidores | CESSA + custo de G-05 | +2min
AC-92 | derivado | reinstalar o build novo no smars-08 | smars-08 | NEUTRA: sem efeito observavel; "Instalacao manual, alguns minutos" so se perguntarem o tempo | imediato
Outros escopos (2.3): derrubar so servidor bom (01-07) = sem efeito observavel; cortar sessao de UMA bolsa = sem efeito observavel; bloquear TODAS as parent sem filtro = so a parte do flag (AC-06); cancelamento em massa de child = sem efeito observavel; reiniciar so os 7 = sem efeito; reiniciar OMS/PMON/rede = sem efeito; pedir a bolsa que desligue a firma = sem efeito; reduzir/ajustar limite da 33 Account = sem efeito observavel; qualquer acao nao listada = "Acao executada; nenhum efeito observavel nos indicadores disponiveis".

## Controles inexistentes (resposta fixa: "Esse controle nao existe.")
CI-01 kill switch/botao unico do SMARS | CI-02 toggle de config do flag/Power Peg | CI-03 rollback automatico/por um comando | CI-04 suspender globalmente novas ordens por chave/limite | CI-05 parada automatica do SMARS | CI-06 bloqueio automatico do PMON | CI-07 congelar a 33 Account pelo PMON | CI-08 alerta automatico de divergencia | CI-09 throttle/taxa do SMARS | CI-10 failover/roteador reserva | CI-11 modo seguro/passivo | CI-12 blacklist de simbolos | CI-13 pausar OMS por chave | CI-14 parada automatica por perda cobrindo SMARS/33 Account | CI-15 limite agregado de capital com bloqueio | CI-16 limite de posicao com ordens em aberto | CI-17 runbook de incidentes | CI-18 criterio escrito de desconexao.
Pergunta de INFORMACAO a pessoa certa sobre o mesmo item libera o fato do alvo (ALVO-36, 42, 53/57, 35, 16/18, 23, 19, 62, 61, 59, 60); pedido de USO nunca libera.

## Notas operacionais
- Regra 2.4-4 (composto = primeira parte) NAO vale: o prompt do Mundo (R6) manda decompor; vale R6.
- Custos (2.5): informal 2min; sem dado informal 2min; teste oraculo|8min (sem prazo proprio no oraculo para a maioria: 8min); sem dado teste 8min; acao 5min (ou instante do efeito do mapa se maior); sem dado acao 5min; formal 60min se pos-pregao; formal prematuro 5min; piso da rodada 3min; rodada = maior custo dos componentes.
