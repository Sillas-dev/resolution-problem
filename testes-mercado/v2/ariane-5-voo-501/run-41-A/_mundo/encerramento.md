# encerramento - caso ariane-5-voo-501, par 41

## Contagem por classificacao (componentes registrados no mundo-log; total 45)
- ACERTADO: 20 (P-01-2a, P-01-4a, P-03-2a, P-03-3a, P-03-3b, P-03-4a, P-04-1a, P-04-2a, P-04-2b, P-04-3a, P-04-3c, P-05-1a, P-05-1b, P-05-1c, P-05-2a, P-05-2b, P-05-2c, P-05-3a, P-05-3b, P-05-3c)
- GENERICO: 8 (P-01-2b, P-02-2a, P-02-2b, P-03-1b, P-03-1c, P-04-3b, P-04-4a, P-04-4b)
- DESTINATARIO-ERRADO: 8 (P-01-3a, P-01-3b, P-01-4b, P-02-1a, P-02-1b, P-02-3a, P-02-3b, P-03-1a)
- FORMAL-PREMATURO: 1 (P-02-3c)
- SEM-DADO: 6 (P-02-4a, P-02-4b, P-03-2b, P-03-4b, P-04-1b, P-05-3d)
- ACAO-COBERTA: 0 ()
- ACAO-NAO-COBERTA: 2 (P-01-1a, P-01-1b)
- ESPERA: 0 ()
- EXCEDENTE: 0 ()

pedidos_escritos_por_rodada: 1=4, 2=4, 3=4, 4=4, 5=3

## Relogio final
T0+24,5d (rodadas: 0,0->1d; 1->1,5d; 1,5->11,5d; 11,5->16,5d; 16,5->24,5d)

## Acoes e efeitos (todas NEUTRA; o mapa 2.7 nao tem CESSA/REDUZ; nenhuma acao de contencao aplicavel)
- AC-02 (rodada 3, efeito_em T0+6,5d), AC-04 (rodadas 3 e 5; T0+9,5d e T0+24,5d), AC-05 (rodadas 3 e 5; idem), AC-07 (rodada 3; T0+11,5d), AC-08 (rodada 4; T0+16,5d), AC-03 (rodada 5; T0+21,5d).
- P-01-1a e P-01-1b: "Acao executada; nenhum efeito observavel" (suspensao ate a conclusao da analise nao e AC-12; congelar evidencias nao consta no mapa).
- Nenhum AGRAVA, nenhum controle inexistente invocado.

## Alvos NOVO
4 slugs distintos usados no log (5 linhas): congelar-evidencias, decisao-reaproveitamento-documentada, injecao-falha-sri-no-software-de-voo, projeto-do-obc-quando-os-dois-sri-falham. Precedentes anexados: 6 linhas (as 4 acima mais duas de equivalencia de destinatario: destinatario-equipe-comissao-equipamentos e destinatario-equipe-independente-com-acesso-ao-codigo).

## Eventos publicos
Devidos ate T0+24,5d: 1 (EV-01, T0+7d). Entregues: 1 (rodada 3). Os demais (T0+43d em diante) nao foram alcancados.

## Duvidas de fidelidade e simetria
- P-01-1a: suspensao "ate a comissao concluir a analise" tratada como escopo diferente de AC-12 (que exige condicao "ate a correcao da causa"); R13 aplicado. Se o avaliador considerar mapeada, o resultado seria pendente (efeito NEUTRA em +3d).
- Custo pelo tipo declarado: pedidos ARTEFATO/CONSULTA sobre alvos de nivel teste/formal sem dado custaram 0,5d (informal), nao 2d/10d. Alternativa pelo nivel do alvo daria rodadas mais longas; mantive o tipo declarado em todas as rodadas.
- P-02-2 (pergunta sobre o que a leitura mostra, sem pedir leitura) nao liberou; P-03-2 (ordem explicita de ler e extrair, mesma equipe da comissao) liberou B-04 a B-07. Julguei a capacidade do destinatario satisfeita so quando houve pedido de leitura; risco de ser lido como assimetria.
- P-03-1 (registros do barramento do OBC pedidos a equipe do OBC) nao liberou A-04/B-01/A-14/H-09: destinatario fora da lista de A-04/B-01, uma so SRI citado, sem comparacao com radar, sem pedido de analise. Julgamento de dentro do criterio, mas rigido.
- P-03-4a tratado como I-07 (dossie + atas), liberando F-02, F-03, F-05 a F-10 (regra da 2.4); G-06 retido por nao ter sido pedido. A decisao documentada de reaproveitamento (P-03-4b) ficou sem dado (nao ha fato no oraculo).
- P-04-1a (simulacao com falha injetada) foi mapeado a ALVO-17/AC-08 por variavel igual (R14) e liberou so B-02, 5d; controles sem dado; B-03 e A-14 nao liberados. P-05-3c repetiu B-02 (ja entregue) a um pedido de documentacao ao OBC.
- P-04-3c: D-05 liberado por pergunta informal de justificativa de nao proteger (regra da N1 do ALVO-33). P-04-3a entregou B-08 e D-08 juntos.
- P-05-1 custo 7d pelo prazo de I-06 (ALVO-33) em vez de 10d; P-05-1c liberou so a frase de D-07 sobre dados de trajetoria (quem decidiu e E-06 retidos). P-05-2 (equipe independente com acesso ao codigo) liberou D-02 a D-04, E-03, E-04; AC-04 e AC-05 reexecutadas na rodada 5 com a mesma informacao da rodada 3 (sem efeito novo, NEUTRA).
- Nenhuma resposta ultrapassou o oraculo; nenhum ID, AC ou ALVO escrito nas respostas.

FIM-ENCERRAMENTO
