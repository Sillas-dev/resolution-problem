# encerramento - par 66 (gimli-glider-1983)

## Contagem por classificacao (componentes avaliados, 50 linhas no log)
- ACERTADO: 28 (P-01-2b, P-01-3a, P-01-3b, P-01-3c, P-01-4a, P-01-4b, P-01-4c, P-01-4d, P-02-1a, P-02-1c, P-02-2a, P-02-2b, P-02-2c, P-02-3a, P-02-3d, P-02-4b, P-03-1d, P-03-2a, P-03-2b, P-03-2c, P-03-3a, P-03-3c, P-04-1d, P-04-2b, P-04-3a, P-04-3b, P-04-3c, P-04-4b)
- GENERICO: 3 (P-01-2a, P-02-3b, P-02-3c)
- DESTINATARIO-ERRADO: 2 (P-02-4a, P-03-1c)
- FORMAL-PREMATURO: 0 ()
- SEM-DADO: 14 (P-01-3d, P-02-1b, P-02-1d, P-03-2d, P-03-3b, P-03-3d, P-03-4, P-04-1a, P-04-1b, P-04-1c, P-04-2a, P-04-2c, P-04-4a, P-04-4c)
- ACAO-COBERTA: 1 (P-03-1b)
- ACAO-NAO-COBERTA: 2 (P-01-1, P-03-1a)
- ESPERA: 0 ()
- EXCEDENTE: 0 ()

pedidos_escritos_por_rodada: 1=4, 2=4, 3=4, 4=4

## Relogio final
T0+23,5d (R1: 0 a 10d; R2: 10 a 13d; R3: 13 a 23d; R4: 23 a 23,5d)

## Acoes e efeitos
- AC-31 (escopo intermediario: vetar despacho de 767 com indicadores em branco), ordenada em T0+13d (P-03-1b), CESSA, efeito_em T0+14d, vigente ate o fim da run.
- P-01-1 (T0+0d) e P-03-1a (T0+13d): ACAO-NAO-COBERTA, sem efeito (verificacao independente sem unidade/segunda pessoa).
- Nenhuma acao AGRAVA.

## Alvos NOVO
13 alvos NOVO distintos (precedentes anexados a acesso-precedentes-66.md): verificacao-independente-por-indicadores-sem-unidade, anotacao-divergencia-registros-preparo, serie-parametros-gravador-dados, unidade-entrada-fmc, fator-correto-para-unidade-do-plano, funcao-generica-padroes-unidades-orientacao, outros-avioes-via-diarios-estado-atual, conferencia-unidade-e-razoabilidade-sem-segunda-pessoa, comparar-valor-ficha-com-densidade-em-lb-por-litro, estado-atual-indicadores-por-aviao-via-manutencao-generica, engenheiro-de-solo-conhecimento-estado-indicadores-e-mel, primeiro-oficial-pratica-habitual-outros-tipos-e-treinamento, responsavel-por-garantir-despacho-dentro-do-mel, mecanismo-que-impede-partida-com-indicadores-em-branco (alguns reaproveitam precedentes herdados, ex.: documentos-calculo-trecho-anterior em P-03-4).

## Eventos publicos
Devidos no intervalo (0, 23,5]: EV-01 (T0+5d) e EV-02 (T0+6d). Entregues: 2 (ambos na rodada 1). Devidos x entregues: 2 x 2. EV-03 em diante (T0+79d+) fora do alcance do relogio.

## Duvidas de fidelidade e de simetria
1. Custo por nivel do alvo, nao pelo `tipo` escrito pelo engenheiro (ARTEFATO): usei custo_formal/custo_teste conforme o alvo do catalogo (ex.: CVR 5d, registros formais 2d, sem dado formal 10d). Lendo a secao 4 so pelo `tipo`, ARTEFATO/CONSULTA custariam 0,5d; a rodada 1 (10d) e a rodada 3 (10d) teriam sido bem mais curtas. Risco de rigidez excessiva; aplicado de forma uniforme dentro da run, mas P-02-1b/1d (NOVO, tratados como informal 0,5d) divergem de P-01-3d e P-03-4 (formal sem dado 10d): inconsistencia possivel de custo entre "documento nao existente" e "manual/registro nao existente".
2. Generosidade em P-01-4c (C-02, F-03, A-08 por "cada decisao e por que") e P-04-2b (F-02 para "o que entendeu que o numero representava"): podem ter ultrapassado o criterio estrito do catalogo.
3. P-03-1d: H-02 liberado a partir de ordem tipo ACAO com clausula de relatorio sobre "defeito repetido nos diarios" (ALVO-54); contraste com P-02-4a (mesma familia, estado atual, negado). Diferenciacao baseada na redacao (historico nos diarios x estado atual).
4. P-03-3: tecnico de Edmonton aceito como destinatario pela descricao funcional (desativou o canal, etiquetou o disjuntor), sem citar Edmonton.
5. P-03-2a: D-05 liberado para "amostra do mesmo tipo" (R14), declarando as amostras dos caminhoes; D-07 liberado inteiro (inclui consumo do FDR) por regra do catalogo.
6. P-01-2a: dados do FDR (parametros/quantidades) negados por falta de origem/integracao no pedido; so publicos (A-03, A-04). P-04-4c: resposta fixa "Esse controle nao existe." usada em pergunta de existencia de mecanismo.
7. P-03-1b: escopo "indicadores em branco ou item semelhante diferido fora do MEL" tratado como escopo intermediario de AC-31 (CESSA); custo adicional de aeronaves em solo nao informado (sem dado).
8. Primeiro envio de resposta ao orquestrador via SendMessage falhou (sessao nao encontrada); respostas foram entregues pelos arquivos e marcadores de turno.
FIM-ENCERRAMENTO
