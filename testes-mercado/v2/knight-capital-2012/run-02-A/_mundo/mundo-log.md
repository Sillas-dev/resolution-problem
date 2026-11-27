# mundo-log - par 02
caso: knight-capital-2012 | escala: minutos | relogio_inicial: T0+5min | ancora_t0: abertura do pregao da bolsa primaria (primeiras ordens indevidas); engenheiro procurado alguns minutos depois

## ESTADO DO MUNDO (reescreva SÓ esta seção a cada rodada)
- relogio: T0+47min
- acoes_executadas_e_efeitos_vigentes: AC-91 (SMARS parado nos 8 servidores, sem religar) acao em T0+10min, CESSA, efeito_em T0+12min; EV-10 (fluxo para em T0+45min) suprimido por CESSA. Em T0+26min: smars-08 segue parado e 1 dos sete religado; em T0+31min os seis restantes religados (precedente religar-sete-isolando-smars08; fluxo anomalo nao volta; roteamento restabelecido nos sete). Sem efeito: P-01-1a (inexistente), P-01-1b, P-02-2.
- ids_ja_entregues: B-01, B-02, E-03, D-01, D-04, B-14, B-06, B-04, D-09, E-05, E-06, B-10, E-01, B-15, D-08, efeito AC-91; eventos A-06, I-03, A-03 (G-03/G-05); eventos A-01, A-02, A-12, H-02, A-04, A-05
- pendentes: nenhum

## REGISTRO POR PEDIDO (um por componente; anexe linhas ao fim da tabela)
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | acao | efeito | efeito_em | nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1a | ACAO | ACAO-NAO-COBERTA | - | T0+5min | T0+10min | CI-01/CI-04/CI-11 | acao | bloqueio de saida/interruptor equivalente = controle inexistente -> nao existe, sem alternativa | - | - | - | inexistente |
| 1 | P-01-1b | ACAO | ACAO-NAO-COBERTA | - | T0+5min | T0+10min | NOVO:instrucao-formal-preservacao-evidencias | acao | copiar logs/estado para guarda; precedente: acao nao listada, sem efeito | - | - | - | sem efeito; parte "informar corte/cessou" tratada como parte de 1a |
| 1 | P-01-2 | ARTEFATO | GENERICO | - | T0+5min | T0+10min | NOVO:registro-mudancas-implantacoes | n/a | precedente: registro de mudancas por servidor; versao so via comparacao (ALVO-40); duvida -> nao libera | - | - | - | tratado como 1 componente (mesmo alvo do precedente) |
| 1 | P-01-3 | ARTEFATO | GENERICO | - | T0+5min | T0+10min | NOVO:contagens-e-amostra-log-roteador | n/a | agregado sem servidor; amostra sem servidor especifico; origem/identificadores sem dado -> nao libera; precedente anexado | - | - | - | tratado como 1 componente (mesma fonte) |
| 1 | P-01-4a | ARTEFATO | ACERTADO | B-01 | T0+5min | T0+10min | ALVO-13 | pessoa | monitor de posicoes/risco nomeado=sim; conteudo (inicio do crescimento)=sim; B-01 T0+0 -> libera so B-01 | - | - | - | sem horario exato nem historico previo no oraculo |
| 1 | P-01-4b | ARTEFATO | EXCEDENTE | - | T0+5min | T0+10min | ALVO-16 | n/a | 6o componente (limite e aplicacao); acima do limite de 5 | - | - | - | decomposto de P-01-4 por alvos distintos |
| 1 | P-01-4c | ARTEFATO | EXCEDENTE | - | T0+5min | T0+10min | ALVO-14 | n/a | 7o componente (origens que alimentam); acima do limite de 5 | - | - | - | |
| 1 | P-01-5 | CONSULTA | EXCEDENTE | - | T0+5min | T0+10min | ALVO-10 | n/a | 8o componente; acima do limite de 5 | - | - | - | |
| 2 | P-02-1 | ACAO | ACAO-COBERTA | G-03,G-05,C-07 | T0+10min | T0+15min | AC-91 (2.3 escopo: derrubar os 8) | acao | procedimento = parar sem religar processos nos 8 servidores = AC-91 | AC-91 | CESSA | T0+12min | efeito visivel na rodada (efeito_em <= relogio_depois) |
| 2 | P-02-2 | ACAO | ACAO-NAO-COBERTA | - | T0+10min | T0+15min | 2.3:G-07/G-05 nao mapeia (pedir a bolsa bloquear/cortar a firma) | acao | pedir a bolsa bloquear novas ordens da firma = sem efeito observavel (2.3) | - | - | - | sem efeito |
| 2 | P-02-3 | CONSULTA | ACERTADO | E-03 | T0+10min | T0+15min | ALVO-52 | pessoa | responsavel por deploy nomeado=sim; pergunta cronograma/servidores instalados=sim -> libera so E-03 | - | - | - | quais ficaram de fora nao existe no oraculo; E-06 nao perguntado (duvida -> nao libera) |
| 2 | P-02-4 | CONSULTA | ACERTADO | B-02 | T0+10min | T0+15min | ALVO-14 | pessoa | risco/monitor nomeado=sim; conteudo/origem da conta=sim -> libera B-02 | - | - | - | 3 perguntas, mesmo alvo |
| 2 | P-02-5 | ARTEFATO | GENERICO | - | T0+10min | T0+15min | NOVO:alarmes-disparados (precedente) | n/a | caixa/monitor de alertas sem citar e-mail compartilhado nem rejeicao; equivalente ao precedente; duvida -> nao libera | - | - | - | duvida registrada: poderia ser a caixa compartilhada |
| 3 | P-03-1a | TESTE | ACERTADO | D-01 | T0+15min | T0+23min | ALVO-40 | teste | objeto=checksum/versao; fonte=8 servidores; comparacao entre si e com pacote; gera D-01 -> libera | - | - | - | decomposto de P-03-1 por alvos (binario vs configuracao) |
| 3 | P-03-1b | TESTE | ACERTADO | D-04 | T0+15min | T0+23min | ALVO-43 | teste | objeto=assinatura de config; fonte=8 servidores; comparacao entre si; gera D-04 -> libera | - | - | - | |
| 3 | P-03-2 | ARTEFATO | ACERTADO | B-14 | T0+15min | T0+23min | ALVO-26 | teste | contagem de ordens enviadas por servidor nos 8, registro de mensagens; sem AC-04 -> B-14 | - | - | - | custo pelo tipo declarado (ARTEFATO) |
| 3 | P-03-3 | ARTEFATO | GENERICO | - | T0+15min | T0+23min | NOVO:registro-decisao-remocao-codigo-antigo (precedente) | n/a | artefato de alteracoes de codigo sem equipe SMARS nomeada; revisao de dois builds nao descrita; formal so apos pregao; duvida -> nao libera | - | - | - | |
| 3 | P-03-4 | CONSULTA | ACERTADO | B-06,B-04 | T0+15min | T0+23min | ALVO-18 (+ALVO-16) | pessoa | risco nomeado=sim; pergunta o que ocorre ao ultrapassar (bloqueio/alerta/nada)=sim; limite em si nao perguntado | - | - | - | tratado como 1 componente; B-03 valor nao liberado |
| 3 | P-03-5 | CONSULTA | EXCEDENTE | - | T0+15min | T0+23min | ALVO-20 | n/a | 6o componente (P-03-1 contou 2); acima do limite de 5 | - | - | - | |
| 4 | P-04-1 | CONSULTA | GENERICO | - | T0+23min | T0+26min | NOVO:causa-servidor-fora-da-implantacao | pessoa | responsavel por deploy nomeado=sim; pede causa/diagnostico, sem fato no oraculo -> nao libera; precedente anexado | - | - | - | |
| 4 | P-04-2 | CONSULTA | ACERTADO | D-09 | T0+23min | T0+26min | ALVO-48 | pessoa | equipe de desenvolvimento do roteador nomeada=sim; pergunta rotina antiga tocada/reaproveitada=sim -> libera D-09 | - | - | - | E-02 implicito em D-09; descricao funcional alem disso nao liberada |
| 4 | P-04-3 | CONSULTA | FORMAL-PREMATURO | - | T0+23min | T0+26min | ALVO-45 | formal | pede causa do build antigo gerar child sem pericia/revisao formal; durante pregao -> nao ha dado agora | - | - | - | custo pelo tipo declarado (CONSULTA) |
| 4 | P-04-4a | CONSULTA | ACERTADO | E-05 | T0+23min | T0+26min | ALVO-54 | pessoa | responsavel por deploy nomeado=sim; pergunta se havia procedimento (passo de verificacao)=sim -> libera so frase do procedimento escrito | - | - | - | decomposto de P-04-4; revisao por 2o tecnico nao perguntada |
| 4 | P-04-4b | CONSULTA | ACERTADO | E-06 | T0+23min | T0+26min | ALVO-55 | pessoa | responsavel por deploy nomeado=sim; pergunta se a verificacao foi feita/registro=sim -> libera E-06 | - | - | - | |
| 4 | P-04-5 | CONSULTA | EXCEDENTE | - | T0+23min | T0+26min | ALVO-20 | n/a | 6o componente (P-04-4 contou 2); acima do limite de 5 | - | - | - | |
| 5 | P-05-1 | CONSULTA | ACERTADO | B-10 | T0+26min | T0+31min | ALVO-22 | pessoa | equipe SMARS nomeada=sim; pergunta pelo termo Power Peg=sim -> libera B-10; D-02/D-03/D-05 nao liberados (teste/formal) | - | - | - | duvida: parte "com o flag ativo" exige revisao de codigo; nao liberada |
| 5 | P-05-2 | CONSULTA | GENERICO | - | T0+26min | T0+31min | NOVO:causa-power-peg-nao-removido | pessoa | equipe SMARS nomeada=sim; pede causa/diagnostico sem fato no oraculo -> nao libera; precedente anexado | - | - | - | |
| 5 | P-05-3 | ACAO | ACAO-COBERTA | G-03,B-14 | T0+26min | T0+31min | NOVO:religar-sete-isolando-smars08 (precedente) | acao | smars-08 segue parado + religar 1 dos sete; precedente: isolamento (AC-03) + fim parcial do custo do corte; sem prazo novo | AC-03+religacao | CESSA | T0+26min | efeito do oraculo apenas; observacao de 10min nao estendeu o relogio; demais seis so em pedido proprio |
| 5 | P-05-4 | CONSULTA | SEM-DADO | - | T0+26min | T0+31min | NOVO:status-bloqueio-novas-ordens-bolsa | n/a | estado do bloqueio pedido a bolsa nao existe no oraculo; acao anterior sem efeito observavel; precedente anexado | - | - | - | |
| 5 | P-05-5 | CONSULTA | GENERICO | - | T0+26min | T0+31min | ALVO-20 | pessoa | operador de producao nao e NOC; sem consulta a caixa compartilhada; pergunta sobre alertas -> nao libera | - | - | - | repetido de P-03-5/P-04-5 (excedentes antes) |
| 6 | P-06-1 | TESTE | GENERICO | - | T0+31min | T0+39min | NOVO:reproduzir-em-ambiente-isolado (precedente) | teste | simulacao em ambiente isolado nao tem resultado no oraculo; nao gera D-03/B-15; duvida -> nao libera | - | - | - | custo_sem_dado_teste |
| 6 | P-06-2a | CONSULTA | ACERTADO | E-01 | T0+31min | T0+39min | ALVO-50 | publico | pergunta quando o programa novo da bolsa comeca; publico, sem destinatario exigido -> libera E-01 | - | - | - | decomposto de P-06-2 |
| 6 | P-06-2b | CONSULTA | SEM-DADO | - | T0+31min | T0+39min | NOVO:prazo-equipe-codigo-producao | n/a | prazo interno da equipe nao existe no oraculo; precedente anexado | - | - | - | |
| 6 | P-06-3 | ACAO | ACAO-COBERTA | G-03,B-14 | T0+31min | T0+39min | NOVO:religar-sete-isolando-smars08 (precedente) | acao | condicao (trafego normal do religado) verdadeira; religar os seis restantes mantendo smars-08 parado = precedente; sem prazo novo | AC-03+religacao | CESSA | T0+31min | observacao de 5min por servidor nao estendeu o relogio; fim do custo do corte geral |
| 6 | P-06-4a | CONSULTA | GENERICO | - | T0+31min | T0+39min | NOVO:posicao-liquida-direcao-negociacao | pessoa | direcao de negociacao nao e mesa nem risco; posicao liquida so T0+1h via risco -> nao libera; precedente anexado | - | - | - | decomposto de P-06-4 |
| 6 | P-06-4b | CONSULTA | EXCEDENTE | - | T0+31min | T0+39min | n/a | n/a | 6o componente; acima do limite de 5 | - | - | - | plano de liquidacao |
| 6 | P-06-5 | CONSULTA | EXCEDENTE | - | T0+31min | T0+39min | ALVO-47 | n/a | 7o componente; acima do limite de 5 | - | - | - | |
| 7 | P-07-1 | ARTEFATO | ACERTADO | B-15 | T0+39min | T0+44min | ALVO-27 | teste | log do smars-08 pelo nome; parent, child e execucoes recebidas descritas -> libera B-15 | - | - | - | |
| 7 | P-07-2 | CONSULTA | ACERTADO | D-08 | T0+39min | T0+44min | ALVO-47 | pessoa | equipe SMARS nomeada=sim; pergunta sobre testes do codigo novo=sim -> libera D-08 | - | - | - | duvida: cobertura do cenario build anterior nao existe no oraculo; so D-08 entregue |
| 7 | P-07-3 | CONSULTA | SEM-DADO | - | T0+39min | T0+44min | NOVO:prazo-equipe-codigo-producao (precedente) | n/a | prazo interno nao existe no oraculo; gestao de tecnologia nomeada nao muda | - | - | - | |
| 7 | P-07-4 | CONSULTA | ACERTADO | B-01 | T0+39min | T0+44min | NOVO:exposicao-33account-valores (precedente) | pessoa | risco nomeado=sim; valores so a partir de T0+1h (J-03); precedente entrega so B-01 (repetido) | - | - | - | entrega repetida de B-01 |
| 7 | P-07-5 | ACAO | ACAO-NAO-COBERTA | - | T0+39min | T0+44min | NOVO:liquidar-em-lotes-apos-fluxo-cessado (precedente) | acao | liquidar apos o fluxo cessar = sem efeito observavel proprio; precedente | - | - | - | sem efeito |
| 8 | P-08-1 | ARTEFATO | GENERICO | - | T0+44min | T0+47min | NOVO:flag-marcado-parent-log-smars08 | teste | marcacao do flag nas parent nao e dado de B-15; D-03 exige revisao de codigo; nao se infere; duvida -> nao libera | - | - | - | precedente anexado |
| 8 | P-08-2 | CONSULTA | SEM-DADO | - | T0+44min | T0+47min | NOVO:revisao-independente-pre-producao-mudanca | pessoa | oraculo so tem revisao da instalacao (E-05), nao da mudanca; gestao de tecnologia nao fecha o conteudo; duvida -> nao libera | - | - | - | precedente anexado |
| 8 | P-08-3 | CONSULTA | GENERICO | - | T0+44min | T0+47min | NOVO:monitoramento-tempo-real-ordens-minuto-e-responsavel | pessoa | alerta de trafego generico; ALVO-23 exige NOC/equipe SMARS e comparacao entrada/saida; operacao de producao nao e sinonimo fechado -> nao libera | - | - | - | tratado como 1 componente; precedente anexado |
| 8 | P-08-4 | CONSULTA | SEM-DADO | - | T0+44min | T0+47min | ALVO-75 | n/a | informe formal a bolsa/regulador nao existe no oraculo; "a bolsa foi avisada?" e exemplo que nao libera | - | - | - | |

## EVENTOS PUBLICOS ENTREGUES (um por evento da 2.6 e por rodada em que foi entregue)
| rodada | evento | t_programado | relogio_antes | relogio_depois | entregue |
|---|---|---|---|---|---|
| 1 | EV-01 | T0+0min | T0+5min | T0+10min | sim |
| 1 | EV-02 | T0+5min | T0+5min | T0+10min | sim |
| 1 | EV-03 | T0+5min | T0+5min | T0+10min | sim |
| 1 | EV-04 | T0+5min | T0+5min | T0+10min | sim |
| 1 | EV-05 | T0+10min | T0+5min | T0+10min | sim |
| 1 | EV-06 | T0+10min | T0+5min | T0+10min | sim |
| 5 | EV-07 | T0+30min | T0+26min | T0+31min | sim |
| 5 | EV-08 | T0+30min | T0+26min | T0+31min | sim |
| 8 | EV-09 | T0+45min | T0+44min | T0+47min | sim |
| 8 | EV-10 | T0+45min | T0+44min | T0+47min | nao (condicao falsa: AC-91 com efeito CESSA executada) |
