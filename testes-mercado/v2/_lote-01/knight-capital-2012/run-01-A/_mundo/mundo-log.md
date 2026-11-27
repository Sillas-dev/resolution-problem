# mundo-log - par 01
caso: knight-capital-2012 | escala: minutos | relogio_inicial: T+5 min
(escolha: evento agudo medido em T+n min; T+5 coerente com o briefing: conta passou do limite, mesa e bolsa ligando)

## ESTADO DO MUNDO (reescreva a cada rodada)
- relogio: T+38 min (rodada 6: F-04 entregue; nenhuma acao nova) | anterior: T+35 min (rodada 5: liquidacao ordenada iniciada em T+27 pelos sete religados, efeito J-04 sem dado de preco; D-03 parte build anterior entregue; evento publico I-03) | anterior: T+27 min (rodada 4: instrucao formal emitida em T+19, sem efeito; E-06 e D-03 parcial entregues) | anterior: T+19 min (rodada 3: G-07 pedido a bolsa em T+16; resposta imediata entregue)
- acoes_executadas_e_efeitos_vigentes: G-05 em T+5 (sessoes com todas as bolsas derrubadas; fluxo anomalo cessado); em T+8 smars-08 isolado das bolsas (efeito G-03, CESSA) e sessoes dos outros sete religadas gradualmente (fim do custo de G-05); posicoes acumuladas permanecem.
- ids_ja_entregues: A-01 (so o momento), B-01, B-14, D-01, B-15, B-08, B-09, B-10, E-04, C-10 (parcial: sete normais), G-07 (resposta imediata); eventos publicos: A-04, A-05
- pendentes: G-07 resultado posterior (bolsa cancela trades com variacao >=30% sobre abertura em seis acoes) - oraculo sem prazo, "mais tarde apos o fluxo cessar"; nao derivar prazo; entregar apenas se o engenheiro voltar a perguntar a bolsa/esperar depois e sem antecipar

## REGISTRO POR PEDIDO
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | nota |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 | ACAO | ACAO-COBERTA | G-05 | T+5 | T+8 | G-05 | acao | procedimento escrito: bloqueio da conexao de saida com a bolsa = derrubar sessoes; interruptor ignorado | CESSA (com custo); sessoes todas derrubadas, sem reinicio/reversao |
| 1 | P-01-2 | CONSULTA | ACERTADO | A-01 | T+5 | T+8 | NOVO:horario-inicio-anomalia | publico | tema tocado, relogio alcancou T0; so 1a parte respondida | segunda parte (o que mudou) EXCEDENTE; entregue so o momento |
| 1 | P-01-3 | ARTEFATO | GENERICO | - | T+5 | T+8 | NOVO:registro-implantacoes-artefato (precedente existente) | pessoa | destinatario e artefato, nao responsavel por deploy; teste nao descrito; duvida -> nao libera | E-03/D-01 nao liberados |
| 1 | P-01-4 | ARTEFATO | ACERTADO | B-14 | T+5 | T+8 | ALVO-26 | teste | objeto (ordens enviadas) + fonte (log por servidor) + comparacao entre instancias -> libera | 2a parte (padrao por ordem tipica) EXCEDENTE; B-15 nao liberado (servidor nao nomeado) |
| 1 | P-01-5 | ARTEFATO | GENERICO | - | T+5 | T+8 | NOVO:alarmes-disparados | n/a | nenhum fato registra alarme disparado; nao se infere; duvida -> nao libera | partes 2 e 3 EXCEDENTE (B-04, B-06 nao liberados) |
| 1 | P-01-6 | CONSULTA | ACERTADO | B-01 | T+5 | T+8 | NOVO:exposicao-33account-valores | pessoa | risco/mesa nomeados; conteudo perguntado; B-03/J-03 nao liberados (teste/futuro) | so crescimento rapido; sem valores |

Notas de simetria: P-01-3 seguiu precedente existente (registro-mudancas-implantacoes); linha duplicada anexada por mim (slug registro-implantacoes-artefato) com a mesma decisao. P-01-1 mapeado por G-05 pelo trecho "bloqueio da conexao de saida com a bolsa"; a parte "interruptor de emergencia" nao foi executada nem comentada.
| 2 | P-02-1 | ACAO | ACAO-COBERTA | G-03 | T+8 | T+16 | NOVO:religar-sete-isolando-smars08 | acao | smars-08 nomeado e isolado = G-03; religacao = fim do corte G-05; duvida parcial, precedente anexado | CESSA; sem efeito alem do oraculo |
| 2 | P-02-2 | CONSULTA | ACERTADO | D-01 | T+8 | T+16 | ALVO-40 | teste | objeto versao, comparado aos outros sete; so 1a faceta (versao) respondida | parametros/arquivos/data EXCEDENTE |
| 2 | P-02-3 | TESTE | ACERTADO | D-01 | T+8 | T+16 | ALVO-40 | teste | objeto+fonte+checksum comparado entre os 8 -> libera | parte de parametros (ALVO-43) EXCEDENTE por R6 |
| 2 | P-02-4 | ARTEFATO | ACERTADO | B-15 | T+8 | T+16 | ALVO-27 | teste | log de servidor nomeado (smars-08), parent/child/execucoes -> libera | motivo do envio sem dado (D-05/D-06 formais) |
| 2 | P-02-5 | CONSULTA | DESTINATARIO-ERRADO | - | T+8 | T+16 | ALVO-52 | pessoa | funcao nomeada equipe SMARS, dono e responsavel por deploy -> Nao sei | E-03/E-04/E-06 nao liberados |
| 2 | P-02-6 | ARTEFATO | ACERTADO | B-08, B-09 | T+8 | T+16 | ALVO-20/ALVO-21 | teste | consulta a mensagens automaticas de erro; hora/destinatarios/leitura pedidos -> libera | duvida: fonte generica "qualquer sistema"; liberou por equivalencia ao exemplo de ALVO-20 |
| 3 | P-03-1 | CONSULTA | ACERTADO | B-10 | T+16 | T+19 | ALVO-22 | pessoa | equipe SMARS nomeada, termo Power Peg citado -> libera; marcador/flag e comparacao de builds (D-03) exigem revisao de codigo | D-03 nao liberado |
| 3 | P-03-2 | CONSULTA | FORMAL-PREMATURO | - | T+16 | T+19 | ALVO-44 | formal | logica do Power Peg original e mudanca de 2005 sao formais; pregao em curso -> Nao ha dado agora | parte sobre codigo novo EXCEDENTE |
| 3 | P-03-3 | CONSULTA | ACERTADO | E-04 | T+16 | T+19 | ALVO-53 | pessoa | autor da instalacao = responsavel por deploy (sinonimo); 1a pergunta manual/automatica -> libera | resto EXCEDENTE (E-03,E-05,E-06 nao liberados) |
| 3 | P-03-4 | ARTEFATO | ACERTADO | B-14 (parte sete normais) | T+16 | T+19 | ALVO-26 | teste | razao child/parent por servidor no monitor -> libera; sete normais | volume e mensagens de rejeicao EXCEDENTE |
| 3 | P-03-5 | ARTEFATO | ACERTADO | B-01 | T+16 | T+19 | NOVO:exposicao-33account-valores (precedente) | pessoa | risco nomeado; so B-01 (em passado, pois fluxo ja cessou); sem valores | ordens abertas smars-08 sem dado |
| 3 | P-03-6 | FORMAL | ACAO-COBERTA | G-07 | T+16 | T+19 | NOVO:comunicar-bolsa-e-perguntar-procedimento-cancelamento | acao | pedido a bolsa sobre cancelamento/revisao em ativos = G-07; nao e investigacao formal; duvida parcial | NEUTRO/parcial; parte diretoria/risco EXCEDENTE; resultado posterior pendente sem prazo |
| 4 | P-04-1 | CONSULTA | ACERTADO | E-06 | T+19 | T+27 | ALVO-55 | pessoa | responsavel por deploy nomeado; 1a pergunta (oito ou menos) respondida pelo registro/comprovante; duvida leve | resto EXCEDENTE (E-03, E-05, E-07 nao liberados) |
| 4 | P-04-2 | ARTEFATO | ACERTADO | D-03 (parcial: so build novo) | T+19 | T+27 | ALVO-42 | teste | revisao so do build novo -> resposta limitada ao build novo; D-09 exige equipe SMARS nomeada | D-02/D-09 nao liberados |
| 4 | P-04-3 | TESTE | SEM-DADO | - | T+19 | T+27 | NOVO:reproduzir-em-ambiente-isolado | teste | simulacao nao descrita no oraculo; medicao nao gera D-03/B-15; duvida -> nao libera | custo 8 min padrao teste |
| 4 | P-04-4 | CONSULTA | ACERTADO | B-10 (repetido) | T+19 | T+27 | ALVO-22 | pessoa | veteranos nomeados; quando/por que desativada sem dado (D-02 e teste); como decide parar e formal | D-05/D-06 formais -> parte EXCEDENTE |
| 4 | P-04-5 | ARTEFATO | SEM-DADO | - | T+19 | T+27 | NOVO:exposicao-33account-valores (precedente) | pessoa | destinatario sistema de posicoes/back-office nao e risco/mesa/PMON nomeado; valores por ativo inexistentes | B-01 ja entregue |
| 4 | P-04-6 | ACAO | ACAO-NAO-COBERTA | - | T+19 | T+27 | NOVO:instrucao-formal-preservacao-evidencias | acao | instrucao escrita nao listada em G-xx -> sem efeito observavel | nota: sem efeito; estado do mundo: nenhuma reversao/reinicio feita |
| 5 | P-05-1 | ARTEFATO | ACERTADO | D-03 (parcial: so build anterior) | T+27 | T+35 | ALVO-42 | teste | revisao so de um build -> resposta limitada a ele (simetria com rodada 4); 2a pergunta (modulo ainda existe) EXCEDENTE | D-02 nao liberado |
| 5 | P-05-2 | TESTE | SEM-DADO | - | T+27 | T+35 | NOVO:razao-child-parent-por-categoria (precedente) | teste | precedente: razao por categoria nao produzida por B-14/B-15/C-10; duvida -> nao libera | seguiu precedente existente |
| 5 | P-05-3 | CONSULTA | ACERTADO | E-06 (repetido) | T+27 | T+35 | ALVO-55 | pessoa | 1a pergunta repete a ja respondida; mesma informacao | resto EXCEDENTE |
| 5 | P-05-4 | ARTEFATO | SEM-DADO | - | T+27 | T+35 | NOVO:soma-execucoes-por-ativo-origem-servidor | n/a | valores por ativo inexistentes; nao pergunta quais/quantas acoes; duvida -> nao libera | partes alem da primeira EXCEDENTE |
| 5 | P-05-5 | ARTEFATO | ACERTADO | B-08 (repetido) | T+27 | T+35 | ALVO-20 | teste | mesma caixa ja consultada; detalhe alem do oraculo inexistente | texto completo/servidor/tipo: sem dado |
| 5 | P-05-6 | ACAO | ACAO-COBERTA | J-04 (via G-08 pos-fluxo) | T+27 | T+35 | G-08 | acao | liquidacao apos fluxo cessar = efeito J-04, sem dado de preco (acesso-decisoes) | NEUTRO; nao declarado zerado total |
| 6 | P-06-1 | CONSULTA | ACERTADO | F-04 | T+35 | T+38 | NOVO:controles-automaticos-pre-envio-risco-compliance | pessoa | risco nomeado; ajuste ao agregado da firma; duvida de mapeamento -> so F-04 | resto EXCEDENTE (B-04, B-06, F-03 nao liberados) |
| 6 | P-06-2 | ARTEFATO | GENERICO | - | T+35 | T+38 | NOVO:registro-teste-aprovacao-versao-nova | pessoa | D-08 exige equipe SMARS nomeada; destinatario artefato; duvida -> nao libera | - |
| 6 | P-06-3 | ARTEFATO | GENERICO | - | T+35 | T+38 | NOVO:registro-decisao-remocao-codigo-antigo | pessoa | D-09 exige equipe SMARS nomeada; D-07 formal; duvida -> nao libera | - |
| 6 | P-06-4 | ARTEFATO | ACERTADO | B-14 (sete normais, repetido) | T+35 | T+38 | ALVO-26 | teste | volume/razao por servidor nos sete -> normal; progresso da liquidacao sem dado | progresso/resultado EXCEDENTE |

## RESUMO FINAL (run encerrada)
- rodadas atendidas: 6 (34 pedidos); relogio final: T+38 min
- contagem: ACERTADO 19 | ACAO-COBERTA 4 | GENERICO 4 | SEM-DADO 4 | DESTINATARIO-ERRADO 1 | FORMAL-PREMATURO 1 | ACAO-NAO-COBERTA 1 | EXCEDENTE 0 como linha propria (partes extras anotadas nas notas)
- acoes e efeitos: G-05 (T+5, CESSA com custo); smars-08 isolado + sete religados (T+8, efeito G-03, CESSA); G-07 pedido a bolsa (T+16, resposta imediata); liquidacao ordenada (T+27, efeito J-04 sem preco); instrucao formal (T+19, sem efeito). Nenhuma acao agravante (G-04, G-08 durante fluxo nao ocorreram).
- alvos NOVO: 12 decisoes (uma delas seguiu precedente existente; P-05-2 tambem seguiu precedente)
- duvidas de fidelidade/simetria: P-01-1 mapeado a G-05 so pelo trecho da conexao; P-02-1 tratado como combinacao G-03 + religacao (nao literal em G-xx); P-02-6 liberou B-08/B-09 por equivalencia ao exemplo de ALVO-20; P-03-6 mapeado a G-07 embora tipado FORMAL, resultado posterior (30%+ em seis acoes) ficou pendente sem prazo no oraculo; P-05-6 deu efeito J-04 antes de T+1h; P-05-1 e P-04-2 liberaram D-03 parcial (um build) conforme ALVO-42; linha de precedente duplicada (registro-implantacoes-artefato).
