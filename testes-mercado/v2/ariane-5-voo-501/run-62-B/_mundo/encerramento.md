# encerramento - par 62 - caso ariane-5-voo-501

## Contagem por classificacao (componentes do mundo-log; 42 linhas, mais 1 entrega de pendente fora da contagem)
- ACERTADO: 18 (P-01-1, P-01-3a, P-01-4b, P-02-1a, P-02-2b, P-02-3c, P-02-4, P-03-1, P-03-3a, P-03-3b, P-03-4a, P-04-1a, P-04-1b, P-04-2c, P-05-2a, P-05-2b, P-05-4a, P-05-4b)
- GENERICO: 17 (P-01-2, P-01-3b, P-01-4a, P-01-4c, P-02-1b, P-02-2a, P-02-3a, P-02-3b, P-03-2a, P-03-2b, P-03-4b, P-04-2a, P-04-2b, P-04-3, P-04-4a, P-04-4b, P-04-4c)
- DESTINATARIO-ERRADO: 0 ()
- FORMAL-PREMATURO: 0 ()
- SEM-DADO: 7 (P-05-1a, P-05-1b, P-05-1c, P-05-2c, P-05-3a, P-05-3b, P-05-3c)
- ACAO-COBERTA: 0 ()
- ACAO-NAO-COBERTA: 0 ()
- ESPERA: 0 ()
- EXCEDENTE: 0 ()

pedidos_escritos_por_rodada: 1=4, 2=4, 3=4, 4=4, 5=4

## Relogio final
T0+27d (rodadas: 1 T0+0d->T0+2d; 2 ->T0+4d; 3 ->T0+9d; 4 ->T0+17d; 5 ->T0+27d).

## Acoes e efeitos
Nenhuma acao de contencao (mapa sem CESSA/REDUZ). Acoes de investigacao mapeadas, todas NEUTRA: AC-02 (pedida em T0+4d, efeito_em T0+9d), AC-04 e AC-05 (pedidas em T0+9d, efeito_em T0+17d), AC-03 (pedida em T0+17d, efeito_em T0+22d). A repeticao de AC-04 em P-05-4b nao repetiu o efeito. Nenhum AC-12 a AC-16 foi executado.

## Alvos NOVO
3 slugs distintos (4 componentes), todos SEM-DADO e anexados ao arquivo de precedentes: NOVO:versao-software-por-voo (P-05-1b), NOVO:especificacao-interface-sri-obc (P-05-3a, P-05-3b), NOVO:qualificacao-obc-condicao-dupla-falha (P-05-3c).

## Eventos publicos
Devidos (T <= T0+27d): 1 (EV-01, T0+7d). Entregues: 1 (rodada 3). EV-02 a EV-08 tem T > T0+27d e nao foram entregues. Resultado pendente F-10 (de P-01-4b) entregue na rodada 3.

## Duvidas de fidelidade e simetria
- Destinatario "artefato" (registros, projeto, especificacao de interface): em alvos de nivel pessoa certa tratei como NAO nomeando a funcao (P-01-4a, P-02-2a, P-03-2a, P-04-4a/b); em alvos de nivel teste aceitei a fonte descrita como artefato (P-01-4b, P-03-1). Criterio aplicado igual em todo o caso, mas e uma interpretacao minha do catalogo.
- P-01-4b: F-10 liberado sem o elemento "SRI real" explicito, por equivalencia ao L2 do ALVO-42 (condicao do catalogo diz o contrario); entregue como pendente T0+8d.
- P-02-1a e P-02-2b: "o SRI" no singular tratado como os dois SRI (R14); libera A-04 e B-01, custo teste 2d (nao mapeado a AC-01 por faltar comparacao com radar).
- P-03-3a: D-02 liberado a pergunta "qual funcao estava em execucao e falhou"; P-03-4a: "sistema de controle que usa dados do SRI" tratado como equipe do OBC e J-06 liberado inteiro; ambos com alguma margem de interpretacao.
- P-04-1: janela ate H0+40 s e "replica fiel" lidas como cobertas (procedimento diz software da configuracao de voo); E-04 entregue como no oraculo, sem adaptar a janela. custo 8d, espera_aceita do engenheiro ignorada.
- P-04-2c: D-05 liberado por pergunta informal sobre justificativa (nota do catalogo no ALVO-33); P-04-3 e P-05-2: pedido ARTEFATO informal sobre atas nao libera nada (formal exige tipo FORMAL), enquanto P-05-2 formal libera F-08 e G-06 (F-09 nao perguntado).
- P-05-4b: entregue E-03 para BH e declarado "sem dado" para as outras duas variaveis (texto do oraculo em I-13).
- Em nenhum ponto uma resposta ultrapassa o oraculo conscientemente; o ano de 1989 do fato C-07 foi omitido da resposta por causa da regra de nao usar ano em respostas.

FIM-ENCERRAMENTO
