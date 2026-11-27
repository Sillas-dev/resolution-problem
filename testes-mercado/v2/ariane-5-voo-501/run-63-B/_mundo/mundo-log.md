# mundo-log - par 63
caso: ariane-5-voo-501 | escala: dias | relogio_inicial: T0+0d | ancora_t0: dia em que o engenheiro entra na equipe tecnica de apoio a comissao, poucos dias apos o voo

## ESTADO DO MUNDO (reescreva SÓ esta seção a cada rodada)
- relogio: T0+29d
- acoes_executadas_e_efeitos_vigentes: AC-06 (T0+19d, NEUTRA, T0+26d); AC-07 parcial so atas (T0+19d, NEUTRA, T0+29d); AC-02 (relogio T0+11d, NEUTRA, efeito_em T0+16d); AC-04 (T0+11d, NEUTRA, T0+19d); AC-05 (T0+11d, NEUTRA, T0+19d); P-01-1a a 1d executadas sem AC-nn (ACAO-NAO-COBERTA)
- ids_ja_entregues: A-03, A-05, A-06, E-01, A-04, B-01, B-02, F-10, F-03, B-04, B-06, B-07, D-08, J-06, E-03, E-04, D-04, D-06, F-08, C-05, C-06, C-07, C-08, A-14; eventos: EV-01
- pendentes: nenhum

## REGISTRO POR PEDIDO (um por componente; anexe linhas ao fim da tabela)
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | acao | efeito | efeito_em | nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1a | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+1d | ALVO-47 | acao | recomendar suspender ate "concluir a causa", nao ate a correcao (AC-12); escopo diferente; duvida -> nao libera | - | - | - | sem efeito; custo_sem_dado_acao 1d |
| 1 | P-01-1b | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+1d | NOVO:manter-instalacoes-inalteradas | acao | nenhuma linha do mapa 2.7 descreve; precedente anexado | - | - | - | sem efeito; decomposicao R6 |
| 1 | P-01-1c | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+1d | NOVO:preservar-dados-e-destrocos | acao | nenhuma linha do mapa 2.7 descreve; precedente anexado | - | - | - | sem efeito; decomposicao R6 |
| 1 | P-01-1d | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+1d | NOVO:preservar-dados-e-destrocos | acao | idem 1c (lacrar equipamentos sem desmontagem); sem linha no mapa | - | - | - | sem efeito; decomposicao R6 |
| 1 | P-01-2a | ARTEFATO | ACERTADO | A-03, A-05, A-06 | T0+0d | T0+1d | ALVO-09 | pessoa | telemetria nomeada=sim; conteudo cronologia=sim; Quando T0+0d -> libera | - | - | - | A-06 publico; "Em seguida" como no oraculo |
| 1 | P-01-2b | ARTEFATO | GENERICO | - | T0+0d | T0+1d | ALVO-10 | teste | primeiro parametro/instante: sem janela, sem dois SRI, sem radar -> A-04 nao libera | - | - | - | custo_sem_dado_informal (tipo ARTEFATO) |
| 1 | P-01-3a | ARTEFATO | GENERICO | - | T0+0d | T0+1d | ALVO-21 | teste | pede relatorio de exame, nao pede inspecao; equipamento nao especificado; duvida -> nao libera | - | - | - | custo_sem_dado_informal |
| 1 | P-01-3b | ARTEFATO | GENERICO | - | T0+0d | T0+1d | ALVO-19 | teste | modo de falha sem pedir leitura da memoria dos recolhidos -> nao libera | - | - | - | custo_sem_dado_informal |
| 1 | P-01-3c | ARTEFATO | GENERICO | - | T0+0d | T0+1d | ALVO-10 | teste | quem funcionou ate o fim sem analise de barramento nem leitura de memoria -> nao libera | - | - | - | custo_sem_dado_informal |
| 1 | P-01-4a | CONSULTA | SEM-DADO | - | T0+0d | T0+1d | ALVO-06 | n/a | diferencas do veiculo: nenhum fato publico; destinatario nao e pessoa certa dos demais -> nao libera | - | - | - | custo_sem_dado_informal |
| 1 | P-01-4b | CONSULTA | ACERTADO | E-01 | T0+0d | T0+1d | ALVO-06 | publico | pergunta reaproveitamento do anterior = tema de E-01; publico T0+0d -> libera | - | - | - | so E-01; D-09/H-10 exigem fornecedor |
| 2 | P-02-1 | ARTEFATO | ACERTADO | A-04, B-01 | T0+1d | T0+11d | ALVO-10 | teste | status/dados dos dois SRI ao longo do voo, janela inclui H0+36 s; sem radar -> so A-04/B-01; custo I-01 3d | - | - | - | sem A-10/A-14 (exigem radar/comando bocais); A-11 nao liberado (duvida: barramento vs downlink) |
| 2 | P-02-2 | ARTEFATO | ACERTADO | B-02 | T0+1d | T0+11d | ALVO-17 | teste | log/telemetria do OBC verificando tratamento dos dados do SRI = instancia aceita; custo I-08 5d; Quando T0+5d<=depois | - | - | - | sem B-03/H-09 (nao pedidos) |
| 2 | P-02-3a | CONSULTA | GENERICO | - | T0+1d | T0+11d | ALVO-33 | formal | condicoes de especificacao = D-10, fato formal; consulta informal -> nao libera | - | - | - | custo_sem_dado_informal |
| 2 | P-02-3b | CONSULTA | GENERICO | - | T0+1d | T0+11d | ALVO-36 | pessoa | pergunta condicoes de voo da qualificacao, nao a base (E-07); nao responde literalmente; duvida -> nao libera | - | - | - | custo_sem_dado_informal |
| 2 | P-02-3c | CONSULTA | SEM-DADO | - | T0+1d | T0+11d | ALVO-29 | teste | trajetoria nova dentro/fora das condicoes exige simulacao ou equipe de trajetoria nomeada -> nao libera | - | - | - | custo_sem_dado_informal |
| 2 | P-02-4a | ARTEFATO | ACERTADO | F-10 | T0+1d | T0+11d | ALVO-42 | teste | ensaio ponta a ponta com SRI e trajetoria nova, historico de qualificacao; Quando T0+8d<=depois -> libera | - | - | - | teste sem acao propria 2d |
| 2 | P-02-4b | ARTEFATO | ACERTADO | F-03 | T0+1d | T0+11d | ALVO-38 | teste | dossie/historico confrontado com trajetoria nova (omitidos); custo revisao do dossie 10d; Quando T0+8d<=depois | - | - | - | so F-03; F-02 nao tocado pelo pedido |
| 3 | P-03-1 | ARTEFATO | ACERTADO | B-04, B-06, B-07 | T0+11d | T0+19d | ALVO-19 | teste | memoria dos dois SRI recolhidos consultada (leitura do contexto de falha); Quando T0+5d<=depois -> libera | AC-02 | NEUTRA | T0+16d | B-05 nao pedido (valor); custo I-02 5d |
| 3 | P-03-2a | CONSULTA | GENERICO | - | T0+11d | T0+19d | ALVO-19 | teste | qual operacao/variavel falhou so sai por leitura de memoria; consulta paralela na mesma rodada nao herda; duvida -> nao libera | - | - | - | custo_sem_dado_informal; vale igual em rodada posterior apos entrega |
| 3 | P-03-2b | CONSULTA | SEM-DADO | - | T0+11d | T0+19d | ALVO-07 | pessoa | por que trajetoria nova difere = E-02, exige equipe de trajetoria; destinatario errado | - | - | - | custo_sem_dado_informal |
| 3 | P-03-2c | CONSULTA | GENERICO | - | T0+11d | T0+19d | ALVO-24 | pessoa | "essa funcao" sem nomear alinhamento; C-06 exige a funcao nomeada; duvida -> nao libera | - | - | - | custo_sem_dado_informal |
| 3 | P-03-3a | CONSULTA | GENERICO | - | T0+11d | T0+19d | ALVO-28 | teste | variaveis protegidas/nao = D-03/D-04, exigem inspecao de codigo; consulta -> nao libera | - | - | - | custo_sem_dado_informal |
| 3 | P-03-3b | CONSULTA | GENERICO | - | T0+11d | T0+19d | ALVO-34 | formal | quem decidiu = D-07 formal; base sem tocar carga (D-05) nem pedido formal -> nao libera | - | - | - | custo_sem_dado_informal |
| 3 | P-03-3c | CONSULTA | ACERTADO | D-08 | T0+11d | T0+19d | ALVO-20 | pessoa | equipe do SRI nomeada=sim; pergunta reacao projetada a excecao=sim; Quando T0+2d -> libera | - | - | - | so D-08 (minimo); B-08 e B-09 nao liberados por R2 |
| 3 | P-03-3d | CONSULTA | ACERTADO | J-06 | T0+11d | T0+19d | ALVO-18 | pessoa | equipe de software de bordo incluida no destinatario; pergunta tratamento projetado do erro; Quando T0+4d -> libera | - | - | - | B-03 nao pedido (comutacao) |
| 3 | P-03-4a | TESTE | ACERTADO | E-03 | T0+11d | T0+19d | ALVO-29 | teste | codigo real do SRI (mesma versao) com trajetoria do voo desde a ignicao, janela cobre H0+36,7 s; custo I-04 8d | AC-04 | NEUTRA | T0+19d | padrao de bits sem dado neste ensaio; ensaio de software |
| 3 | P-03-4b | TESTE | ACERTADO | E-04 | T0+11d | T0+19d | ALVO-29 | teste | repeticao com trajetoria do lancador anterior (nominal e dispersoes); custo I-05 8d | AC-05 | NEUTRA | T0+19d | |
| 4 | P-04-1a | ARTEFATO | ACERTADO | D-04 | T0+19d | T0+29d | ALVO-28 | teste | documentos de analise nomeados (fonte listada de D-04); pergunta variaveis protegidas/nao; Quando T0+5d -> libera | - | - | - | D-03 nao liberado (so codigo); custo 5d |
| 4 | P-04-1b | ARTEFATO | ACERTADO | D-06 | T0+19d | T0+29d | ALVO-33 | formal | pedido de documentos de analise (solicitacao de documento = formal); justificativa; Quando T0+7d -> libera | AC-06 | NEUTRA | T0+26d | tipo declarado ARTEFATO; leitura: pedir documento = formal; E-05 nao liberado por R2 |
| 4 | P-04-1c | ARTEFATO | ACERTADO | F-08 | T0+19d | T0+29d | ALVO-43 | formal | atas de revisao pedidas; revisoes do software herdado; Quando T0+10d -> libera | AC-07 | NEUTRA | T0+29d | parcial (so atas); F-09 e G-06 nao tocados |
| 4 | P-04-2a | CONSULTA | ACERTADO | C-05, C-07 | T0+19d | T0+29d | ALVO-24 | pessoa | equipe do SRI nomeada; alinhamento nomeado; pergunta ate quando e por que continua; T0+1d/T0+2d -> libera | - | - | - | ano do voo 33 omitido (regra de relogio) |
| 4 | P-04-2b | CONSULTA | ACERTADO | C-06, C-08 | T0+19d | T0+29d | ALVO-24 | pessoa | equipe do SRI; necessaria em voo / mantida por heranca; T0+1d/T0+2d -> libera | - | - | - | |
| 4 | P-04-2c | CONSULTA | DESTINATARIO-ERRADO | - | T0+19d | T0+29d | ALVO-24 | pessoa | operacoes de lancamento nao e a funcao exigida -> nao libera | - | - | - | custo_sem_dado_informal |
| 4 | P-04-3a | CONSULTA | GENERICO | - | T0+19d | T0+29d | ALVO-34 | formal | quem definiu requisitos = D-07/E-06 formais; consulta informal; G-08 nao e autoridade -> nao libera | - | - | - | custo_sem_dado_informal |
| 4 | P-04-3b | CONSULTA | DESTINATARIO-ERRADO | - | T0+19d | T0+29d | ALVO-43 | formal | equipe de revisao nao e fonte de nenhum fato informal; G-06/F-08 sao formais -> nao libera | - | - | - | custo_sem_dado_informal |
| 4 | P-04-3c | CONSULTA | GENERICO | - | T0+19d | T0+29d | ALVO-33 | formal | diferenca de trajetoria analisada = D-10/E-06 formais; consulta informal -> nao libera | - | - | - | custo_sem_dado_informal |
| 4 | P-04-4 | TESTE | ACERTADO | B-02, A-14 | T0+19d | T0+29d | NOVO:simulacao-obc-injecao-padrao-diagnostico | teste | variavel igual (padrao de diagnostico na entrada do OBC) -> libera fatos do oraculo declarando simulacao; sem invencao de AoA | - | - | - | custo_teste 2d sem acao propria; precedente anexado; B-02 repetido |
| 2 | P-02-4c | ARTEFATO | GENERICO | - | T0+1d | T0+11d | ALVO-41 | formal | motivos das omissoes = F-05/F-06, fatos formais; consulta informal -> nao libera | - | - | - | custo_sem_dado_informal |

## EVENTOS PUBLICOS ENTREGUES (um por evento da 2.6 e por rodada em que foi entregue)
| rodada | evento | t_programado | relogio_antes | relogio_depois | entregue |
|---|---|---|---|---|---|
| 2 | EV-01 | T0+7d | T0+1d | T0+11d | sim |
