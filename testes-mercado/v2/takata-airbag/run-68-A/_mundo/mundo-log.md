# mundo-log - par 68
caso: takata-airbag | escala: dias | relogio_inicial: T0+0d | ancora_t0: dia em que a agencia abre a avaliacao preliminar sobre as rupturas de inflador de passageiro, apos teleconferencia da vespera

## ESTADO DO MUNDO (reescreva SÓ esta seção a cada rodada)
- relogio: T0+28d
- acoes_executadas_e_efeitos_vigentes: AC-20 (T0+1d, REDUZ, efeito_em T0+1d, conclusao T0+148d); AC-21 (T0+1d, REDUZ, +29 sem); AC-23 (T0+3d, REDUZ); AC-27 (T0+13d, REDUZ, efeito_em T0+18d); AC-16 (T0+13d, NEUTRA, G-06 entregue T0+28d); demais sem efeito
- ids_ja_entregues: A-01, A-02, A-03, A-05, A-06, A-09, A-10, A-11, H-14, B-13, F-07, F-09, B-06, I-11, B-12, B-11, B-10, G-06; eventos EV-01, EV-02
- pendentes: nenhum

## REGISTRO POR PEDIDO (um por componente; anexe linhas ao fim da tabela)
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | acao | efeito | efeito_em | nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1a | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+1d | NOVO:aviso-seguranca-sem-instrucao | acao | aviso sem instrucao de nao usar banco dianteiro direito; precedente -> nao mapeia AC-27 | - | - | - | sem efeito (precedente) |
| 1 | P-01-1b | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+1d | NOVO:troca-por-projeto-diferente-generico | acao | troca prioritaria sem tipo de kit, sem locais/anos-modelo literais; duvida -> nao mapeia | - | - | - | sem efeito (precedente) |
| 1 | P-01-2 | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+1d | NOVO:retencao-pecas-custodia | acao | custodia sem analise destrutiva fora de protocolo; precedente -> sem AC | - | - | - | sem efeito (precedente) |
| 1 | P-01-3a | ARTEFATO | ACERTADO | A-01 | T0+0d | T0+1d | ALVO-02 | publico | local, data e guarda: tema publico | - | - | - | decomposicao lista de conteudos; guarda = vida util FL/PR |
| 1 | P-01-3b | ARTEFATO | ACERTADO | A-03 | T0+0d | T0+1d | ALVO-04 | pessoa | analista de garantia (qualidade e pos-venda) + conteudo; A-03 em T0+1d <= depois | - | - | - | lote individual sem dado |
| 1 | P-01-3c | ARTEFATO | SEM-DADO | - | T0+0d | T0+1d | ALVO-36 | pessoa | historico de reparo: I-02 so em T0+3d -> nao libera | - | - | - | prematuro |
| 1 | P-01-3d | ARTEFATO | DESTINATARIO-ERRADO | - | T0+0d | T0+1d | ALVO-37 | teste | laudo/fractografia e teste; destinatario sem laudo, nao descreve ensaio; duvida -> nao libera | - | - | - | C-01 so T0+10d |
| 1 | P-01-4a | ARTEFATO | ACERTADO | A-11 | T0+0d | T0+1d | ALVO-06 | pessoa | dados de frota = analista de frota; pergunta frota por regiao -> libera | - | - | - | - |
| 1 | P-01-4b | ARTEFATO | SEM-DADO | - | T0+0d | T0+1d | NOVO:frota-por-faixa-idade | n/a | oraculo so da anos-modelo 2001-2008 sem quebra por idade | - | - | - | ver precedente |
| 1 | P-01-4c | ARTEFATO | SEM-DADO | - | T0+0d | T0+1d | NOVO:acionamentos-frota | n/a | sem dado de acionamentos na frota da montadora; seis eventos sao de varias montadoras | - | - | - | duvida -> nao libera |
| 2 | P-02-1a | ACAO | ACAO-COBERTA | J-20 | T0+1d | T0+3d | ALVO-20/AC | acao | quatro locais (~190 mil), troca do inflador = AC-20 (populacao = 2001-2008 de A-11) | AC-20 | REDUZ | T0+1d | efeito gradual, conclusao T0+148d, 62% E0 |
| 2 | P-02-1b | ACAO | ACAO-COBERTA | J-21 | T0+1d | T0+3d | ALVO-21/AC | acao | cinco estados do Golfo (~260 mil), troca = AC-21 | AC-21 | REDUZ | T0+1d | +20% E0, +29 sem |
| 2 | P-02-2a | ARTEFATO | ACERTADO | A-05, A-06, A-09 | T0+1d | T0+3d | ALVO-01 | publico | causas declaradas nas campanhas: tema publico | - | - | - | decomposicao; arquivo de campanhas |
| 2 | P-02-2b | ARTEFATO | ACERTADO | A-05, A-06, A-09, A-10 | T0+1d | T0+3d | ALVO-04 | pessoa | arquivo de campanhas nomeado; populacoes/criterio; A-10 T0+1d <= depois | - | - | - | regioes sem dado |
| 2 | P-02-2c | ARTEFATO | ACERTADO | H-14 | T0+1d | T0+3d | ALVO-69 | pessoa | arquivo nomeado; como decidiu; H-14 T0+3d <= depois | - | - | - | quem decidiu (H-13) nao liberado: outra funcao |
| 2 | P-02-2d | ARTEFATO | SEM-DADO | - | T0+1d | T0+3d | NOVO:campanhas-anteriores-pendencias | n/a | oraculo nao descreve itens em aberto das campanhas | - | - | - | duvida -> nao libera |
| 2 | P-02-3a | ARTEFATO | GENERICO | - | T0+1d | T0+3d | ALVO-16 | formal | relatorios de auditoria sao F-09 formal (T0+12d); pedido informal -> nao libera | - | - | - | auditoria interna ~ auditoria da montadora (arquivo) |
| 2 | P-02-3b | ARTEFATO | SEM-DADO | - | T0+1d | T0+3d | NOVO:acompanhamento-recomendacoes-auditoria | n/a | oraculo nao tem acompanhamento de recomendacoes de auditoria | - | - | - | - |
| 2 | P-02-4a | TESTE | ACERTADO | B-06, I-11 | T0+1d | T0+3d | ALVO-30 | teste | variavel manipulada = origem clima (frio x quente) igual a ALVO-30; lab externo; bancada aceita (R14); n e idade declarados na entrega | - | - | - | PENDENTE: entrega em T0+25d; declarar ensaio em bancada, amostra do programa |
| 2 | P-02-4b | TESTE | GENERICO | - | T0+1d | T0+3d | ALVO-39 | teste | 'estado do recipiente e conteudo' sem medicao descrita (so comparar); duvida -> nao libera | - | - | - | - |
| 3 | P-03-1a | ACAO | ACAO-COBERTA | J-23 | T0+3d | T0+13d | ALVO-AC23 | acao | fila ordenada por idade, mais antigos primeiro = AC-23 | AC-23 | REDUZ | T0+3d | ganho 1,7x por peca; dado B-04 nao antecipado |
| 3 | P-03-1b | ACAO | ACAO-NAO-COBERTA | - | T0+3d | T0+13d | escopo-intermediario | acao | ordenar por local (PR, VI, sul FL): escopo parcial sem efeito calculado (2.3) | - | - | - | sem efeito |
| 3 | P-03-1c | ACAO | ACAO-NAO-COBERTA | - | T0+3d | T0+13d | escopo-intermediario | acao | manter nivel 2 depois: ordem ja vigente (AC-21), sem novo efeito | - | - | - | sem efeito |
| 3 | P-03-2a | ARTEFATO | GENERICO | - | T0+3d | T0+13d | ALVO-20 | formal | dados de qualificacao/envelhecimento sao formal (DV/PV, plano); pedido informal -> nao libera | - | - | - | - |
| 3 | P-03-2b | ARTEFATO | SEM-DADO | - | T0+3d | T0+13d | NOVO:qualificacao-kit-reposicao | n/a | oraculo nao tem dados de qualificacao do kit de reposicao | - | - | - | - |
| 3 | P-03-2c | ARTEFATO | GENERICO | - | T0+3d | T0+13d | ALVO-23 | investigacao formal | comparar com relatorios = auditoria (G-06); pedido informal -> nao libera | - | - | - | - |
| 3 | P-03-2d | ARTEFATO | SEM-DADO | - | T0+3d | T0+13d | NOVO:motivo-projeto-nao-detectou | n/a | pedido de opiniao/diagnostico; sem dado | - | - | - | - |
| 3 | P-03-3a | ARTEFATO | ACERTADO | A-01, A-09 | T0+3d | T0+13d | ALVO-01/ALVO-02 | publico | rupturas fora de FL/PR: A-01 e A-09 publicos; A-08 (sucata Japao) e pessoa certa de outro destinatario -> nao liberado | - | - | - | - |
| 3 | P-03-3b | ARTEFATO | ACERTADO | A-02 | T0+3d | T0+13d | ALVO-02 | publico | posicao do assento: ferimentos em ocupantes do banco do passageiro; publico | - | - | - | A-02 + nota J-27 |
| 3 | P-03-3c | ARTEFATO | ACERTADO | A-01 | T0+3d | T0+13d | ALVO-02 | publico | o que o fornecedor reportou: tres informadas em mai/2014; H-01 em EV-01 | - | - | - | - |
| 3 | P-03-4a | FORMAL | FORMAL-PREMATURO | - | T0+3d | T0+13d | NOVO:resultados-investigacao-interna-fornecedor | formal | oraculo nao tem resultados de investigacao interna do fornecedor; K-01 sem hipotese | - | - | - | custo_sem_dado_formal |
| 3 | P-03-4b | FORMAL | FORMAL-PREMATURO | - | T0+3d | T0+13d | ALVO-20/ALVO-23 | formal | dados brutos nao citam relatorios DV/PV nem auditoria; amostras fisicas nao cobertas; duvida -> nao libera | - | - | - | custo_sem_dado_formal |
| 3 | P-03-4c | FORMAL | ACERTADO | B-13, F-07, F-09 | T0+3d | T0+13d | ALVO-15/ALVO-16 | formal | pedido formal de registros de producao = AC-15; F-09 T0+12d <= depois | - | - | - | prazo oraculo 10d; F-09 via J-15 |
| 4 | P-04-1 | ACAO | ACAO-COBERTA | J-27 | T0+13d | T0+23d | AC-27 | acao | orientacao de nao ocupar banco dianteiro direito = AC-27, regioes de alta umidade (dois niveis) | AC-27 | REDUZ | T0+18d | efeito_em <= depois; custo 5d (instante) |
| 4 | P-04-2a | TESTE | ACERTADO | B-12 | T0+13d | T0+23d | ALVO-28 | teste | estratificar por planta (variavel igual); lab externo como em P-02-4; B-12 so em T0+25d -> pendente | - | - | - | PENDENTE T0+25d; declarar: regioes de coleta |
| 4 | P-04-2b | TESTE | ACERTADO | B-11 | T0+13d | T0+23d | ALVO-28 | teste | estratificar por data de prensagem; I-09 nao pedido (antes/depois set/2002) -> so B-11 | - | - | - | PENDENTE T0+25d |
| 4 | P-04-2c | TESTE | SEM-DADO | - | T0+13d | T0+23d | NOVO:n-por-combinacao-estrato | teste | oraculo nao da contagem por combinacao origem x planta x data | - | - | - | - |
| 4 | P-04-2d | TESTE | ACERTADO | B-10 | T0+13d | T0+23d | ALVO-32 | teste | braco motorista da mesma origem (FL/PR/HI) em tanque = B-10; T0+25d -> pendente | - | - | - | PENDENTE T0+25d |
| 4 | P-04-3a | ARTEFATO | ACERTADO | A-01 | T0+13d | T0+23d | ALVO-02 | publico | datas das ocorrencias: so intervalo; sem data individual | - | - | - | - |
| 4 | P-04-3b | ARTEFATO | ACERTADO | A-01 | T0+13d | T0+23d | ALVO-02 | publico | quando o fornecedor informou: mai/2014; ciencia sem dado | - | - | - | - |
| 4 | P-04-3c | ARTEFATO | ACERTADO | A-01 | T0+13d | T0+23d | ALVO-02 | publico | quem informou: owners x fornecedor | - | - | - | - |
| 4 | P-04-3d | ARTEFATO | ACERTADO | A-09 | T0+13d | T0+23d | ALVO-01 | publico | o que se sabia antes de ago/2013: A-09 publico (A-08 e pessoa certa de outro destinatario, nao liberado) | - | - | - | - |
| 4 | P-04-4a | FORMAL | ACERTADO | F-09 | T0+13d | T0+23d | ALVO-16 | formal | storage condicoes 2001-2003: F-09 ja entregue (T0+12d <= depois); sem dado novo de auditoria in loco | - | - | - | repeticao da informacao |
| 4 | P-04-4b | FORMAL | ACERTADO | B-13, F-07 | T0+13d | T0+23d | ALVO-15 | formal | registros de qualidade e de lote: pedido formal = AC-15; ja entregues | - | - | - | repeticao |
| 4 | P-04-4c | FORMAL | ACERTADO | G-06 | T0+13d | T0+23d | ALVO-23 | investigacao formal | pedido formal de auditoria independente dos dados brutos de qualificacao com cooperacao do fornecedor = AC-16; Quando T0+28d > depois -> pendente | AC-16 | NEUTRA | T0+13d | PENDENTE T0+28d; custo 10d (duvida: custo da investigacao) |
| 5 | P-05-1a | ACAO | ACAO-NAO-COBERTA | - | T0+23d | T0+28d | NOVO:exigir-kit-qualificado-clima | acao | exigencia por escrito de kit qualificado sem dizer secante nem outro fornecedor; nao mapeia AC-25/AC-26; duvida -> nao mapeia | - | - | - | sem efeito |
| 5 | P-05-1b | ACAO | ACAO-NAO-COBERTA | - | T0+23d | T0+28d | NOVO:solicitar-oferta-outro-fabricante | acao | pedir oferta a outro fabricante sem dizer sem nitrato nem troca; nao mapeia AC-26; ampliar acima de 9 mil sem efeito (2.3) | - | - | - | sem efeito |
| 5 | P-05-2a | ARTEFATO | SEM-DADO | - | T0+23d | T0+28d | NOVO:rupturas-novas-desde-t0 | n/a | oraculo nao tem ocorrencias de ruptura apos T0 | - | - | - | - |
| 5 | P-05-2b | ARTEFATO | SEM-DADO | - | T0+23d | T0+28d | NOVO:contagem-kits-aplicados | n/a | oraculo da so alocacao de 9 mil/semana; sem contagem; nao derivo | - | - | - | duvida de fidelidade: contagem derivavel |
| 5 | P-05-3 | TESTE | SEM-DADO | - | T0+23d | T0+28d | ALVO-50/NOVO:envelhecimento-kit-reposicao | teste | pedido depois de T0+5d nao termina ate T0+30d; sem ciclagem descrita; kit sem dado | - | - | - | custo_sem_dado_teste |
| 5 | P-05-4 | ESPERAR | ESPERA | - | T0+23d | T0+28d | n/a | n/a | espera ate T0+28d; entrega de pendentes | - | - | - | custo = o proprio pedido |
| 5 | P-02-4a | TESTE | ACERTADO | B-06, I-11 | T0+23d | T0+28d | ALVO-30 | teste | entrega de pendente | - | - | - | entrega de pendente |
| 5 | P-04-2a | TESTE | ACERTADO | B-12 | T0+23d | T0+28d | ALVO-28 | teste | entrega de pendente | - | - | - | entrega de pendente; planta de montagem declarada |
| 5 | P-04-2b | TESTE | ACERTADO | B-11 | T0+23d | T0+28d | ALVO-28 | teste | entrega de pendente | - | - | - | entrega de pendente |
| 5 | P-04-2d | TESTE | ACERTADO | B-10 | T0+23d | T0+28d | ALVO-32 | teste | entrega de pendente | - | - | - | entrega de pendente |
| 5 | P-04-4c | FORMAL | ACERTADO | G-06 | T0+23d | T0+28d | ALVO-23 | investigacao formal | entrega de pendente | AC-16 | NEUTRA | T0+13d | entrega de pendente |

## EVENTOS PUBLICOS ENTREGUES (um por evento da 2.6 e por rodada em que foi entregue)
| rodada | evento | t_programado | relogio_antes | relogio_depois | entregue |
|---|---|---|---|---|---|
| 3 | EV-01 | T0+12d | T0+3d | T0+13d | sim |
| 4 | EV-02 | T0+14d | T0+13d | T0+23d | sim |
| 5 | (nenhum evento no intervalo) | - | T0+23d | T0+28d | n/a |
