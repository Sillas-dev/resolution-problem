# mundo-log - par 33
caso: ariane-5-voo-501 | escala: dias | relogio_inicial: T0+0d | ancora_t0: dia em que o engenheiro entra na equipe tecnica que apoia a comissao de inquerito

## ESTADO DO MUNDO (reescreva SÓ esta seção a cada rodada)
- relogio: T0+22,5d
- acoes_executadas_e_efeitos_vigentes: AC-08 (T0+1d, NEUTRA, efeito_em T0+6d); AC-09 (T0+6,5d, NEUTRA, efeito_em T0+20,5d, informacao ja entregue); P-01-1 executada sem AC e sem efeito observavel
- ids_ja_entregues: A-03, A-05, E-01, A-04, B-01, B-02, B-03, H-09, F-04, C-05, C-06, C-07, C-08, E-02, resultado de I-09, K-01 (EV-01), D-08, B-08
- pendentes: nenhum

## REGISTRO POR PEDIDO (um por componente; anexe linhas ao fim da tabela)
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | acao | efeito | efeito_em | nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+1d | ALVO-47 | acao | congelamento de lancamento ate comissao liberar + congelar dados: nao condiciona a correcao; escopo extra; duvida -> nao libera | - | - | - | sem efeito; nao mapeia a AC-12 |
| 1 | P-01-2 | ARTEFATO | ACERTADO | A-03, A-05 | T0+0d | T0+1d | ALVO-09 | pessoa | telemetria nomeada=sim; comportamento nominal/bocais=sim -> libera; canais de propulsao sem objeto especifico (H-02) e sem SRI/radar -> duvida -> nao libera | - | - | - | custo informal |
| 1 | P-01-3 | ARTEFATO | GENERICO | E-01 | T0+0d | T0+1d | ALVO-06 | publico | destinatario sem funcao listada; tema reaproveitamento toca E-01 publico; faixas/revalidacao sao formal/teste -> nao liberam | - | - | - | so o publico |
| 1 | P-01-4 | ARTEFATO | GENERICO | - | T0+0d | T0+1d | ALVO-21 | teste | pede relatorio de exame, nao pede inspecao/leitura (objeto+fonte+como ausentes); sem relatorio -> nao libera | - | - | - | custo informal sem dado |
| 2 | P-02-1 | ARTEFATO | ACERTADO | A-04, B-01 | T0+1d | T0+6d | ALVO-10 | teste | objeto=status/dados de cada SRI no barramento, fonte=telemetria, janela cobre H0+36,7 s -> libera; sem radar: A-10/A-14 nao saem | - | - | - | custo teste 2d |
| 2 | P-02-2 | ARTEFATO | ACERTADO | B-02, B-03, H-09 | T0+1d | T0+6d | ALVO-17 | teste | equipe do OBC; software de voo + dados recebidos do SRI na janela = AC-08 (rotulo equivalente); Resulta em B-02,B-03,H-09 | AC-08 | NEUTRA | T0+6d | custo 5d (I-08); 2.4 libera Resulta em; duvida de equivalencia resolvida pelo mesmo objeto |
| 2 | P-02-3 | ARTEFATO | GENERICO | - | T0+1d | T0+6d | ALVO-33 | formal | tipo ARTEFATO, nao pedido formal; documento/faixas/comparacao sao formal; trecho 'para que serve' sem nomear alinhamento -> duvida -> nao libera | - | - | - | custo informal sem dado; poderia tocar C-01, duvida registrada |
| 2 | P-02-4 | ARTEFATO | ACERTADO | F-04 | T0+1d | T0+6d | ALVO-39 | pessoa | equipe de simulacao/validacao nomeada=sim; pergunta SRI real x simulado=sim -> libera F-04; ensaios com trajetoria e dispensa (F-03/F-05) nao | - | - | - | custo informal; F-04 T0+3d <= relogio_depois |
| 3 | P-03-1 | ARTEFATO | GENERICO | - | T0+6d | T0+6,5d | ALVO-19 | teste | pede decodificar padrao do barramento, nao leitura da memoria dos recolhidos; nao gera o dado -> nao libera | - | - | - | custo informal sem dado |
| 3 | P-03-2 | ARTEFATO | ACERTADO | C-05, C-06, C-07, C-08 | T0+6d | T0+6,5d | ALVO-24 | pessoa | equipe do SRI=sim; pergunta funcao em execucao, por que existe, necessaria apos ignicao=sim -> libera | - | - | - | funcao resolvida por C-05 (spec), sem revelar B-06; leve duvida sobre funcao nao nomeada |
| 3 | P-03-3 | ARTEFATO | ACERTADO | E-02 | T0+6d | T0+6,5d | ALVO-07 | pessoa | equipe de trajetoria=sim; compara grandezas do SRI (velocidade) entre lancadores=sim -> libera E-02 | - | - | - | E-08 nao pedido literalmente |
| 3 | P-03-4 | ARTEFATO | GENERICO | - | T0+6d | T0+6,5d | ALVO-43 | formal | atas/relatorios de revisao = documento formal; tipo ARTEFATO e destinatario sem funcao listada -> nao libera | - | - | - | custo informal sem dado |
| 4 | P-04-1 | TESTE | ACERTADO | I-09 | T0+6,5d | T0+20,5d | ALVO-30 | teste | SRI real/identico + perfil de movimento do voo, janela > 40 s apos modo de voo, bancada -> libera parada; padrao de diagnostico sem dado | AC-09 | NEUTRA | T0+20,5d | custo 14d; injecao eletronica aceita (F-06/F-11); padrao igual ao voo nao coberto |
| 4 | P-04-2 | TESTE | SEM-DADO | - | T0+6,5d | T0+20,5d | ALVO-30 | teste | bancada com perfil do lancador anterior: oraculo nao cobre -> sem dado | - | - | - | custo sem dado teste 2d; poderia tocar ALVO-29, duvida -> nao libera |
| 4 | P-04-3 | CONSULTA | GENERICO | - | T0+6,5d | T0+20,5d | ALVO-28 | teste | pergunta sem pedir inspecao do codigo (D-03/D-04); justificativa nao toca carga (D-05) e e formal (D-06) -> nao libera | - | - | - | custo informal sem dado; pedido tratado como um componente |
| 4 | P-04-4 | CONSULTA | GENERICO | - | T0+6,5d | T0+20,5d | ALVO-34 | formal | pergunta informal vaga sobre responsavel/verificacao; destinatario sem funcao listada; formal -> nao libera | - | - | - | custo informal sem dado |
| 5 | P-05-1 | TESTE | SEM-DADO | - | T0+20,5d | T0+22,5d | ALVO-30 | teste | bancada com velocidade horizontal escalada (nao e voo nem lancador anterior): oraculo nao cobre -> sem dado | - | - | - | custo sem dado teste 2d |
| 5 | P-05-2 | CONSULTA | DESTINATARIO-ERRADO | - | T0+20,5d | T0+22,5d | ALVO-23 | pessoa | destinatario coordenacao de projeto nao e arquiteto industrial (sinonimo nao listado) -> duvida -> nao libera | - | - | - | custo informal sem dado; mesmo tratamento de P-04-4 |
| 5 | P-05-3 | CONSULTA | ACERTADO | D-08, B-08 | T0+20,5d | T0+22,5d | ALVO-20 | pessoa | equipe do SRI=sim; pergunta tratamento de excecao pela especificacao=sim -> libera; porque da escolha e analise p/ novo lancador sem dado | - | - | - | custo informal |
| 5 | P-05-4 | CONSULTA | GENERICO | - | T0+20,5d | T0+22,5d | ALVO-43 | formal | destinatario 'qualquer um', pergunta sobre alertas/decisao = atas (formal) e autoridade; nao libera | - | - | - | custo informal sem dado |

## EVENTOS PUBLICOS ENTREGUES (um por evento da 2.6 e por rodada em que foi entregue)
| rodada | evento | t_programado | relogio_antes | relogio_depois | entregue |
|---|---|---|---|---|---|
| 4 | EV-01 | T0+7d | T0+6,5d | T0+20,5d | sim |
