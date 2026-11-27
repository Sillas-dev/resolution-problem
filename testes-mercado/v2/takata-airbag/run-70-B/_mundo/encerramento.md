# encerramento - par 70, caso takata-airbag

## Contagem por classificacao (54 componentes registrados em 4 rodadas)
- ACERTADO: 23 (R1: P-01-2b, 3a, 4a, 4c; R2: P-02-2a, 2c, 2d, 3a, 4a, 4b, 4c; R3: P-03-2a, 3a, 3b, 4a, 4b, 4c; R4: P-04-2a, 2b, 2c, 2d, 3a, 3c)
- GENERICO: 0 ()
- DESTINATARIO-ERRADO: 4 (P-01-2a, P-01-2c, P-01-2d, P-02-3b)
- FORMAL-PREMATURO: 0 ()
- SEM-DADO: 13 (P-01-3b, 3c, 4b; P-02-2b, 4d; P-03-2b, 2c, 2d, 3c, 4d; P-04-3b, 4a, 4b)
- ACAO-COBERTA: 3 (P-03-1b = AC-23; P-04-1a = AC-25; P-04-1b = AC-24)
- ACAO-NAO-COBERTA: 8 (P-01-1a, 1b; P-02-1a, 1b; P-03-1a, 1c, 1d; P-04-1c)
- ESPERA: 0 ()
- EXCEDENTE: 3 (P-01-2e, P-01-2f, P-04-2e)

pedidos_escritos_por_rodada: 1=4, 2=4, 3=4, 4=4

## Relogio final
T0+38d (rodada 1: T0+0d a T0+10d; rodada 2: ate T0+25d; rodada 3: ate T0+28d; rodada 4: ate T0+38d). Rodada 5 nao processada.

## Acoes e efeitos
- AC-23 (ordenar fila por idade), P-03-1b, executada em T0+25d, REDUZ, efeito_em T0+25d (vigente; nenhuma campanha AC-20 em curso).
- AC-24 (kit do mesmo tipo), P-04-1b, executada em T0+28d, REDUZ, efeito_em T0+28d (vigente).
- AC-25 (kit com secante), P-04-1a, executada em T0+28d, REDUZ fortemente com incerteza, efeito_em T0+98d (pendente; nao entregue, fora do relogio final).
- Nenhuma acao CESSA. Nenhuma AGRAVA. Nenhuma campanha de troca em area (AC-20/21/22), aviso J-27 (AC-27), nao dirigir (AC-29) ou AC de contencao de exposicao executada.

## Alvos NOVO
20 componentes com alvo NOVO (precedente consultado ou anexado); 22 linhas novas anexadas em acesso-precedentes-70.md (alem de 4 herdados, dos quais 2 reutilizados: retencao em custodia e aviso sem instrucao).

## Eventos publicos
Devidos ate T0+38d: 2 (EV-01 em T0+12d, EV-02 em T0+14d). Entregues: 2 (ambos na rodada 2). Nenhum atrasado nem antecipado.

## Duvidas de fidelidade e de simetria
1. Datas de calendario: em R-01-4c entreguei datas e anos de calendario de eventos passados (a regra do relogio proibe). Nao alterei o ja entregue (R8). Nas rodadas seguintes evitei datas de calendario e mantive so anos-modelo.
2. Custo de TESTE: adotei `custo = max(Quando do oraculo - relogio_antes, 2d)` (prazo absoluto). Se a outra run lida com o prazo como duracao a partir do pedido, os relogios divergem a partir da rodada 2 (T0+25d vs T0+35d).
3. Custo de AC-25 (instante_do_efeito +70d): usei custo_acao 1d, seguindo a nota 2.5/preparador (campanhas nao consomem a rodada) e nao a clausula do prompt "ou instante do mapa quando maior".
4. Liberacoes que podem ter sido generosas ou dependeram de julgamento: fractografia (C-01) e curvas de pressao/controle frio (I-11, D-05, D-06) atribuidas a laboratorio independente em vez do laboratorio do fornecedor (precedentes anexados); C-11 liberado para "inspecao e corte" (duvida moderada); C-09 (clausula de local) e C-07 repetido; B-06/B-07/B-08 via "relatorios" de resultados (R3); D-18 para exposicao de inflator novo a ciclos T/UR; H-14 como "razao de outros veiculos ficarem de fora" (R2); A-05/A-07/A-09 no pedido de ocorrencias parecidas (R1, equivalencia com ALVO-01 L2, so trechos de ocorrencia).
5. Rigor possivelmente maior: "estado da vedacao" sem metodo (R2 sem dado) vs C-12 retido em R4 mesmo com metodo parcial; aspecto fisico retido; B-02 nao liberado em R2 (usei I-11, pareado por idade).
6. AC-23 foi aplicada sem campanha de troca ativa; efeito dado literalmente pelo oraculo (1,7x por peca trocada). "Nenhuma substituicao em curso ate o inicio da rodada" (P-04-3c) vem de acesso-decisoes (ALVO-06 N1), nao de ID do oraculo.
7. Decomposicao R6 estrita: P-01-2 gerou 6 componentes (5o e 6o excedentes: fornecedor/lote-planta e condicoes ambientais) e P-04-2 gerou 5 (tabulacao excedente). Em P-04-1 considerei "mais expostos" como populacao-alvo, nao como acao de ordenacao separada. P-04-4 trouxe `espera_aceita: T0+60d`, que nao apliquei (so o tipo ESPERAR avanca o relogio); custou 10d (custo_sem_dado_formal x 2 destinatarios em paralelo).
8. Simetria nos destinatarios nao listados: "relatorios de investigacao" e "base de ocorrencias em campo" = DESTINATARIO-ERRADO; "registro de veiculos em circulacao" = aceito como analista de frota; "engenharia e suprimentos do fornecedor" = aceito. Julgamento por funcao, registrado nos precedentes.
9. Incidente de processo: em R2 inseri linhas de precedente antes da ultima linha existente (violando "so anexacao"); corrigi na mesma rodada movendo exatamente essas linhas para o fim, sem alterar o texto das existentes. Uma busca recursiva na pasta `_mundo` listou um caminho `run-70-B\_mundo\turnos.md` (a pasta da run parece ser um alias); nao li nada fora das minhas pastas.
FIM-ENCERRAMENTO
