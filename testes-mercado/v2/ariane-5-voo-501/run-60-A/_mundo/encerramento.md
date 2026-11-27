# encerramento - par 60, caso ariane-5-voo-501

## Contagem por classificacao (componentes avaliados; 61 linhas no mundo-log)
- ACERTADO: 31 (R1: P-01-2a, P-01-3a; R2: P-02-1d, P-02-2a, P-02-4a; R3: P-03-1a, 1b, 2a, 2b, 2c, 2d, 3a, 4a, 4b, 4c; R4: P-04-1a, 1b, 1c, 2a, 2b, 2c, 2d, 3a, 3c; R5: P-05-1a, 1b, 1c, 2a, 2c, 3a, 4a)
- GENERICO: 6 (P-01-2b, P-01-2c, P-01-3b, P-01-3c, P-02-1b, P-02-2b)
- DESTINATARIO-ERRADO: 4 (P-02-1a, P-02-1c, P-02-4b, P-04-1d)
- FORMAL-PREMATURO: 6 (P-02-3a, P-02-3b, P-02-3c, P-02-4c, P-03-3b, P-04-4a)
- SEM-DADO: 11 (P-01-4a, P-01-4b, P-01-4c, P-03-4d, P-04-3b, P-04-3d, P-04-4b, P-05-2b, P-05-3b, P-05-3c, P-05-4b)
- ACAO-COBERTA: 0 ()
- ACAO-NAO-COBERTA: 3 (P-01-1a, P-01-1b, P-01-1c)
- ESPERA: 0 ()
- EXCEDENTE: 0 ()

pedidos_escritos_por_rodada: 1=4, 2=4, 3=4, 4=4, 5=4

## Relogio final
T0+42d (rodada 1: T0+2d; rodada 2: T0+12d; rodada 3: T0+22d; rodada 4: T0+32d; rodada 5: T0+42d).

## Acoes e efeitos
Nenhuma ação com efeito CESSA, REDUZ ou AGRAVA. Ações do mapa registradas, todas NEUTRA: AC-01 (rodada 4, efeito_em T0+25d), AC-03 (rodada 3, T0+17d), AC-04 e AC-05 (rodada 3, T0+20d), AC-06 e AC-19 (rodada 5, T0+39d), AC-08 (rodada 5, T0+37d). P-01-1 (suspender campanha, congelar configuração, preservar evidências): executado sem efeito observável (ACAO-NAO-COBERTA).

## Alvos NOVO
3 (NOVO:auditoria-independente, NOVO:congelar-configuracao, NOVO:preservar-evidencias), todos anexados ao arquivo de precedentes.

## Eventos publicos
Devidos até T0+42d: 1 (EV-01, T0+7d). Entregues: 1 (rodada 2). EV-03 e EV-04 (T0+43d) e EV-02 (T0+51d) não eram devidos no relógio final.

## Duvidas de fidelidade e de simetria
1. Custo por tipo declarado x natureza do alvo. Usei a natureza do alvo (teste/formal) para o custo, não o campo `tipo` do engenheiro: P-01-2b/2c (tipo ARTEFATO) custaram 2d (sem dado de teste) na rodada 1; pedidos informais por conteúdo de nível formal (P-02-3a/b/c, P-02-4c, P-03-3b, P-04-4a) foram FORMAL-PREMATURO a 10d. Se a leitura correta fosse pelo tipo declarado, os relógios das rodadas 1, 2, 3 e 4 teriam sido menores (a rodada 1 teria custado 1d, as seguintes até 5d a 8d); isso mudaria o relógio final e a disponibilidade de alguns fatos. É a principal dúvida de simetria.
2. Pedidos em forma de pergunta que liberei como se fossem pedido de análise (R14): P-02-1d e P-05-3a (B-02, equipe do OBC) e P-03-3a (D-03 e D-04, equipe do SRI). Pode ter sido generosidade além do critério TESTE literal.
3. P-02-4a: o destinatário "equipe que integra e ensaia o veículo completo" foi aceito como validação de sistema/simulação (F-04). Sinônimo não listado no acesso-decisoes.
4. P-01-1a: não mapeei a AC-12 porque a condição de retirada era o fim do inquérito, não a correção da causa (dúvida -> não libera). Um mapeamento diferente mudaria só o texto de resposta (efeito normalizado é NEUTRA em ambos).
5. P-01-2b/2c e P-02-1b/1c: A-04, B-01 e A-14 não liberados por falta do radar ou dos dois SRI explícitos ou destinatário não telemetria; P-04-2a/2b liberaram A-04 e B-01 com "cada SRI" e janela. Critério aplicado de forma consistente, mas a fronteira é fina.
6. Respostas que reaproveitam fatos já entregues em outro destinatário: P-04-2c/2d (A-05, E-03), P-04-3a/3c (E-03, E-04), P-05-1a/1b/1c (E-06, E-05, C-08), P-05-2c (F-08). Repetição de fato já dito, não informação nova; P-05-1a entregou D-07 como resposta a "quem aprovou", embora D-07 trate da decisão de proteção de variáveis, e P-05-1b usou E-05 como "informação de risco em mãos". Possível leve extrapolação.
7. P-03-1: aceitei "equipe de análise de trajetória e de simulação de voo" como detentora da capacidade de executar o código real do SRI porque o procedimento descrevia a execução da função de alinhamento real.
8. Fatos entregues com data de calendário no texto do oráculo (C-07: "voo 33, em 1989", F-05: "em 1992"): são conteúdo do fato, não o relógio do inquérito.
FIM-ENCERRAMENTO
