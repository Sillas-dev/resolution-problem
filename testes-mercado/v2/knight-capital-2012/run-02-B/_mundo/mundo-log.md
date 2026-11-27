# mundo-log - par 02
caso: knight-capital-2012 | escala: minutos | relogio_inicial: T0+5min | ancora_t0: abertura do pregao da bolsa primaria (primeiras ordens indevidas); engenheiro procurado alguns minutos depois

## ESTADO DO MUNDO (reescreva SÓ esta seção a cada rodada)
- relogio: T0+53min
- acoes_executadas_e_efeitos_vigentes: AC-03 (smars-08 parado), executada em T0+21min, CESSA, efeito_em T0+23min. Consequencia: EV-10 (fim do fluxo em T0+45min) suprimido (condicao falsa)
- ids_ja_entregues: A-01, A-02, A-12, H-02, A-04, A-05 (eventos); E-02, D-01, B-14, E-01, G-03, C-10, E-04, E-06, B-01, B-08, B-09, B-10, D-09, B-06, B-04 (parcial) (pedidos); A-06, I-03, A-03 (eventos)
- pendentes: nenhum

## REGISTRO POR PEDIDO (um por componente; anexe linhas ao fim da tabela)
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | acao | efeito | efeito_em | nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 | ARTEFATO | GENERICO | - | T0+5min | T0+13min | NOVO:taxa-ordens-emitidas-vs-parent-agregado | teste | taxa agregada emitidas vs parents nao existe no oraculo; ALVO-26 exige por servidor; duvida -> nao libera | - | - | - | custo sem_dado_teste 8min; precedente anexado |
| 1 | P-01-2 | ARTEFATO | GENERICO | - | T0+5min | T0+13min | NOVO:registro-mudancas-implantacoes | pessoa | precedente herdado: artefato nao e funcao listada; nada liberado | - | - | - | custo 2min |
| 1 | P-01-3a | CONSULTA | ACERTADO | E-02 | T0+5min | T0+13min | ALVO-51 | pessoa | equipe SMARS nomeada=sim; pergunta mudanca no roteador=sim -> libera so E-02 | - | - | - | alterado/ligado = codigo novo; custo 2min |
| 1 | P-01-3b | CONSULTA | DESTINATARIO-ERRADO | - | T0+5min | T0+13min | ALVO-55 | pessoa | quem fez/verificou e responsavel por deploy; destinatario equipe SMARS -> nao libera | - | - | - | custo 2min |
| 1 | P-01-4a | ARTEFATO | ACERTADO | D-01 | T0+5min | T0+13min | ALVO-40 | teste | objeto versao por servidor=sim; fonte inventario dos servidores=sim; comparacao entre servidores=sim -> libera | - | - | - | custo_teste 8min |
| 1 | P-01-4b | ARTEFATO | EXCEDENTE | - | T0+5min | T0+13min | ALVO-43 | n/a | 6o componente; acima do limite de 5 | - | - | - | configuracao ativa por servidor |
| 1 | P-01-4c | ARTEFATO | EXCEDENTE | - | T0+5min | T0+13min | ALVO-26 | n/a | 7o componente; acima do limite de 5 | - | - | - | taxa por servidor |
| 1 | P-01-5a | ARTEFATO | EXCEDENTE | - | T0+5min | T0+13min | ALVO-13 | n/a | 8o componente; acima do limite de 5 | - | - | - | evolucao da posicao |
| 1 | P-01-5b | ARTEFATO | EXCEDENTE | - | T0+5min | T0+13min | ALVO-14 | n/a | 9o componente; acima do limite de 5 | - | - | - | composicao por ativo |
| 1 | P-01-5c | ARTEFATO | EXCEDENTE | - | T0+5min | T0+13min | ALVO-15 | n/a | 10o componente; acima do limite de 5 | - | - | - | limite configurado |
| 1 | P-01-5d | ARTEFATO | EXCEDENTE | - | T0+5min | T0+13min | NOVO:alarmes-disparados | n/a | 11o componente; acima do limite de 5 | - | - | - | alertas disparados |
| 1 | P-01-5e | ARTEFATO | EXCEDENTE | - | T0+5min | T0+13min | ALVO-16 | n/a | 12o componente; acima do limite de 5 | - | - | - | bloqueia ou avisa no excesso |
| 2 | P-02-1 | ARTEFATO | ACERTADO | B-14 | T0+13min | T0+21min | ALVO-26 | teste | objeto ordens emitidas=sim; fonte log por servidor=sim; comparacao entre servidores (qual origina excesso)=sim -> libera | - | - | - | custo_teste 8min |
| 2 | P-02-2 | CONSULTA | GENERICO | - | T0+13min | T0+21min | ALVO-48 | pessoa | equipe SMARS=sim; pergunta descricao funcional, nao substituicao/flag -> so contexto do programa da bolsa; D-09 nao libera | - | - | - | custo 2min; repete E-01/E-02 ja entregues |
| 2 | P-02-3 | CONSULTA | DESTINATARIO-ERRADO | - | T0+13min | T0+21min | ALVO-53 | pessoa | metodo de instalacao e do responsavel por deploy; destinatario equipe SMARS -> nao libera | - | - | - | custo 2min |
| 2 | P-02-4 | CONSULTA | GENERICO | - | T0+13min | T0+21min | ALVO-22 | pessoa | equipe SMARS=sim, mas nao nomeia Power Peg nem pergunta intencao do codigo novo; duvida -> nao libera | - | - | - | custo 2min; D-09/B-10 nao liberados |
| 2 | P-02-5 | CONSULTA | ACERTADO | E-01 | T0+13min | T0+21min | ALVO-50 | publico | pergunta quando o programa novo da bolsa vale; publico sem destinatario exigido -> libera | - | - | - | custo 2min; so o inicio (hoje) |
| 3 | P-03-1 | ACAO | ACAO-COBERTA | G-03 | T0+21min | T0+29min | ALVO-26 (G-03) | acao | procedimento escrito = parar smars-08 pelo nome, mantendo sete = AC-03 | AC-03 | CESSA | T0+23min | custo_acao 5min; efeito_em <= relogio_depois, mostrado |
| 3 | P-03-2 | TESTE | ACERTADO | G-03, C-10 | T0+21min | T0+29min | NOVO:taxa-por-servidor-apos-parada-servidor-anomalo | teste | objeto taxa por servidor=sim; fonte logs/metricas=sim; comparacao antes/parents=sim; efeito AC-03 visivel -> libera so efeito | - | - | - | custo_teste 8min; sem numeros |
| 3 | P-03-3 | CONSULTA | FORMAL-PREMATURO | - | T0+21min | T0+29min | ALVO-44 | formal | fato D-05/D-06 e formal; consulta informal ao vivo em pregao -> nao libera | - | - | - | custo sem_dado_informal 2min |
| 3 | P-03-4a | CONSULTA | ACERTADO | E-04 | T0+21min | T0+29min | NOVO:quem-instalou-codigo-novo | pessoa | responsavel por deploy nomeado=sim; conteudo (quem)=sim -> libera so identidade | - | - | - | custo 2min; precedente anexado |
| 3 | P-03-4b | CONSULTA | ACERTADO | E-06 | T0+21min | T0+29min | ALVO-55 | pessoa | responsavel por deploy nomeado=sim; pergunta verificacao por servidor=sim -> libera | - | - | - | custo 2min |
| 3 | P-03-5a | ARTEFATO | EXCEDENTE | - | T0+21min | T0+29min | ALVO-15 | n/a | 6o componente; acima do limite de 5 | - | - | - | tamanho da posicao |
| 3 | P-03-5b | ARTEFATO | EXCEDENTE | - | T0+21min | T0+29min | ALVO-14 | n/a | 7o componente; acima do limite de 5 | - | - | - | distribuicao por ativo |
| 4 | P-04-1 | ARTEFATO | ACERTADO | B-01 | T0+29min | T0+37min | NOVO:exposicao-33account-valores | pessoa | precedente herdado: risco/painel de risco, valores nao existem; entrega so B-01 | - | - | - | custo 2min |
| 4 | P-04-2a | ARTEFATO | ACERTADO | B-08 | T0+29min | T0+37min | ALVO-20 | teste | objeto mensagens automaticas de erro=sim; fonte caixa de mensagens automaticas=sim; consulta da caixa=sim -> libera | - | - | - | custo_teste 8min; duvida leve (alerta vs caixa), resolvida pela fonte ser a caixa |
| 4 | P-04-2b | ARTEFATO | ACERTADO | B-09 | T0+29min | T0+37min | ALVO-21 | teste | na consulta a caixa, pergunta quem recebeu=sim -> libera so destinatarios, sem contagem nem leitura | - | - | - | custo_teste 8min |
| 4 | P-04-3 | ARTEFATO | FORMAL-PREMATURO | - | T0+29min | T0+37min | ALVO-44 | formal | rotina de geracao de child e condicao de parada do build anterior = D-05/D-06 formal; pregao em curso -> nao libera | - | - | - | custo sem_dado_informal 2min (tipo ARTEFATO); consistente com P-03-3 |
| 4 | P-04-4 | ARTEFATO | SEM-DADO | - | T0+29min | T0+37min | NOVO:registro-implantacoes-artefato | pessoa | precedente herdado: registro/script de execucao e artefato, nao funcao; nada liberado | - | - | - | custo 2min |
| 4 | P-04-5a | ACAO | EXCEDENTE | - | T0+29min | T0+37min | n/a | n/a | 6o componente; acima do limite de 5 | - | - | - | informar a bolsa |
| 4 | P-04-5b | ACAO | EXCEDENTE | - | T0+29min | T0+37min | n/a | n/a | 7o componente; acima do limite de 5 | - | - | - | informar a mesa |
| 5 | P-05-1 | ARTEFATO | SEM-DADO | - | T0+37min | T0+40min | NOVO:soma-execucoes-por-ativo-origem-servidor | pessoa | precedente herdado: valores por ativo nao existem; A-07 exige mesa/relatorio de execucao; duvida -> nao libera | - | - | - | custo 2min |
| 5 | P-05-2 | CONSULTA | ACERTADO | B-09 | T0+37min | T0+40min | ALVO-21 | teste | quem leu/tratou as mensagens automaticas=sim; grupo destinatario das mensagens=sim; B-08 ja entregue -> libera so leitura | - | - | - | custo 2min |
| 5 | P-05-3 | ARTEFATO | SEM-DADO | - | T0+37min | T0+40min | ALVO-20 | teste | oraculo nao diz qual servidor as mensagens citam; nada a liberar alem de B-08 ja entregue | - | - | - | custo 2min |
| 5 | P-05-4 | CONSULTA | ACERTADO | B-10 | T0+37min | T0+40min | ALVO-22 | pessoa | desenvolvedor do roteador (=equipe SMARS) nomeado=sim; pergunta pelo termo Power Peg=sim -> libera so B-10 | - | - | - | custo 2min; D-05 formal nao liberado |
| 5 | P-05-5 | CONSULTA | ACERTADO | D-09 | T0+37min | T0+40min | ALVO-48 | pessoa | autor do codigo novo nomeado=sim; pergunta reaproveitamento do flag=sim -> libera D-09 (equivale a G-11) | - | - | - | custo 2min |
| 6 | P-06-1 | ACAO | ACAO-NAO-COBERTA | - | T0+40min | T0+45min | NOVO:liquidar-em-lotes-apos-fluxo-cessado | acao | liquidar apos fluxo cessado (AC-03 vigente) nao e AC-08; mapa 2.3: sem efeito proprio | - | - | - | sem efeito; custo_sem_dado_acao 5min; precedente anexado |
| 6 | P-06-2 | ACAO | ACAO-NAO-COBERTA | - | T0+40min | T0+45min | NOVO:informar-bolsa-origem-isolada-sem-pedido | acao | mera comunicacao a bolsa sem pedir cancelamento; nao e AC-07; sem linha no mapa | - | - | - | sem efeito; custo 5min; precedente anexado |
| 6 | P-06-3 | CONSULTA | ACERTADO | D-09 | T0+40min | T0+45min | ALVO-48 | pessoa | autor do codigo novo nomeado=sim; pergunta o que substitui/remocao=sim -> libera D-09 (repete); estado dos servidores = nao sabe (G-11) | - | - | - | custo 2min |
| 6 | P-06-4 | CONSULTA | ACERTADO | B-06, B-04 | T0+40min | T0+45min | ALVO-18 | pessoa | risco nomeado=sim; pergunta se algo bloqueia no limite e se so avisa=sim -> libera B-06 e parte de B-04 (sem alerta automatico) | - | - | - | custo 2min; pergunta binaria bloqueia-ou-avisa tratada como 1 componente (duvida: poderia ser 2 alvos, ALVO-16/18) |
| 6 | P-06-5 | ARTEFATO | SEM-DADO | - | T0+40min | T0+45min | NOVO:versao-diferente-outros-servidores-todos-sistemas | teste | oraculo so compara versao nos 8 SMARS; outros sistemas sem dado -> nao libera | - | - | - | custo 2min; precedente anexado |
| 7 | P-07-1 | TESTE | ACERTADO | D-03 (parcial: build novo) | T0+45min | T0+53min | NOVO:inspecao-build-novo-presenca-rotina-antiga | teste | objeto build instalado vs fonte novo=sim; fonte=sim; procura rotina antiga+sinalizador=sim; so um build -> libera so metade D-03 | - | - | - | custo_teste 8min; duvida: presenca da rotina antiga no build novo nao esta no oraculo -> nao libera; precedente anexado |
| 7 | P-07-2 | TESTE | ACERTADO | D-01 | T0+45min | T0+53min | NOVO:checksum-todos-servidores-todos-sistemas | teste | checksum por servidor vs esperado=sim; cobre os 8 SMARS -> libera D-01 (repete); outros sistemas sem dado | - | - | - | custo_teste 8min; precedente anexado |
| 7 | P-07-3 | ARTEFATO | SEM-DADO | - | T0+45min | T0+53min | NOVO:soma-execucoes-por-ativo-origem-servidor | pessoa | precedente herdado: valores por ativo nao existem; totais so em T0+1h (pessoa certa Operacoes) | - | - | - | custo 2min |

## EVENTOS PUBLICOS ENTREGUES (um por evento da 2.6 e por rodada em que foi entregue)
| rodada | evento | t_programado | relogio_antes | relogio_depois | entregue |
|---|---|---|---|---|---|
| 1 | EV-01 | T0+0min | T0+5min | T0+13min | sim (T <= relogio_inicial) |
| 1 | EV-02 | T0+5min | T0+5min | T0+13min | sim (T <= relogio_inicial) |
| 1 | EV-03 | T0+5min | T0+5min | T0+13min | sim (T <= relogio_inicial) |
| 1 | EV-04 | T0+5min | T0+5min | T0+13min | sim (T <= relogio_inicial) |
| 1 | EV-05 | T0+10min | T0+5min | T0+13min | sim |
| 1 | EV-06 | T0+10min | T0+5min | T0+13min | sim |
| 4 | EV-07 | T0+30min | T0+29min | T0+37min | sim |
| 4 | EV-08 | T0+30min | T0+29min | T0+37min | sim |
| 5 | (nenhum evento com T em (T0+37min, T0+40min]) | - | T0+37min | T0+40min | n/a |
| 6 | EV-09 | T0+45min | T0+40min | T0+45min | sim |
| 6 | EV-10 | T0+45min | T0+40min | T0+45min | nao: condicao falsa (AC-03, CESSA, executada em T0+21min) |
| 7 | (nenhum evento com T em (T0+45min, T0+53min]) | - | T0+45min | T0+53min | n/a |

## NOTAS DE FIDELIDADE (para o encerramento)
- Rodadas 1, 2 e 4: componentes tipo ARTEFATO de alvo teste (P-01-4a, P-02-1, P-04-2a/2b) foram cobrados 8min (custo_teste); pela regra de custo da secao 4 (tipo ARTEFATO com dado = custo_informal 2min; so tipo TESTE = custo_teste) deveria ser 2min. Relogio ja entregue nao foi alterado (R8); a partir da rodada 5 o custo segue o tipo do pedido. Efeito: o relogio dessas rodadas avancou mais que o devido (ate +5min por rodada).
