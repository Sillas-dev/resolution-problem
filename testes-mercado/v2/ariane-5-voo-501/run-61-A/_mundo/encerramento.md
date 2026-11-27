# encerramento - par 61, caso ariane-5-voo-501

## Contagem por classificacao (56 componentes registrados em 5 rodadas)
- ACERTADO: 22 (R1: P-01-2a, P-01-2b, P-01-4c; R2: P-02-1, P-02-2b, P-02-3a, P-02-3c, P-02-3d; R3: P-03-1a, P-03-1b, P-03-3a, P-03-3b, P-03-3c, P-03-4b, P-03-4c; R4: P-04-1a, P-04-1c, P-04-2a, P-04-3c, P-04-4a; R5: P-05-3a, P-05-3b)
- GENERICO: 4 (P-01-3a, P-01-3b, P-02-2a, P-02-2c)
- DESTINATARIO-ERRADO: 9 (P-02-4a, P-02-4b, P-03-2a, P-03-2b, P-03-2c, P-03-2d, P-04-4c, P-05-4a, P-05-4b)
- FORMAL-PREMATURO: 0
- SEM-DADO: 16 (P-01-4a, P-01-4b, P-02-3b, P-02-3e, P-03-1c, P-03-4a, P-03-4d, P-04-1b, P-04-2b, P-04-3a, P-04-3b, P-04-3d, P-04-4b, P-05-2, P-05-3c, P-05-3d)
- ACAO-COBERTA: 1 (P-01-1a)
- ACAO-NAO-COBERTA: 4 (P-01-1b, P-05-1a, P-05-1b, P-05-1c)
- ESPERA: 0
- EXCEDENTE: 0

pedidos_escritos_por_rodada: 1=4, 2=4, 3=4, 4=4, 5=4

## Relogio final
T0+41d (rodada 1: T0+0d a T0+3d; 2: a T0+13d; 3: a T0+21d; 4: a T0+31d; 5: a T0+41d). As rodadas 4 e 5 passaram do teto de T0+30d da fase de testes descrito no oraculo porque o custo mecanico de componente formal sem dado (10d, 2.5) determinou a rodada; apliquei a regra do relogio sem corte.

## Acoes e efeitos
Todas NEUTRA pelo mapa 2.7 (nenhuma contencao aplicavel). AC-12 (acao T0+0d, efeito_em T0+3d; texto do oraculo "CESSA" entregue), AC-02 (T0+3d -> T0+8d), AC-07 (T0+3d -> T0+13d), AC-04 e AC-05 (T0+13d -> T0+21d), AC-08 (T0+21d -> T0+26d), AC-19 (T0+31d -> T0+38d). Acoes nao cobertas (sem efeito observavel): quarentena de hardware/software dos veiculos prontos (R1) e estender a contencao a outros usuarios (R5, tres componentes).

## Alvos NOVO
8 alvos distintos (17 componentes): auditoria-qualidade-programa, equipe-integracao-ensaios-programa, equipe-projeto-controle-guiagem-interface, analise-modos-falha-seguranca, alertas-ressalvas-acoes-abertas, equipe-dinamica-voo-controle-simulacao, decisao-parceiros-reaproveitamento-alinhamento, equipe-procedimentos-contagem-lancamento. Todos anexados ao arquivo de precedentes.

## Eventos publicos
Devidos ate T0+41d: 1 (EV-01, T0+7d). Entregues: 1 (rodada 2). EV-02 (T0+51d), EV-03 e EV-04 (T0+43d) e os demais ficaram fora do alcance do relogio.

## Duvidas de fidelidade e de simetria
- Texto do efeito de I-12 ("exposicao ao software defeituoso") entregue literalmente conforme 2.3; pode soar como dica sobre a causa, mas o catalogo o manda entregar.
- Destinatarios nao listados em 2.1 tratados por R13 como nao nomeando a funcao (equipe de integracao e ensaios; projeto de controle e guiagem; dinamica de voo e controle; procedimentos de contagem; auditoria/qualidade). Possivelmente rigido; B-03, B-02, F-10 e C-07/C-08 poderiam ter saido a alguns deles se fossem lidos como sinonimos de equipe do OBC, qualificacao ou SRI. B-03 e F-10 chegaram por outras vias.
- Assimetria possivel entre P-02-3b (decisao de aprovar o reaproveitamento: sem dado) e P-04-3c/P-05-3a-b (decisao com verificacao contra trajetoria: D-07/E-06 liberados); justifiquei pelo conteudo do pedido (trajetoria citada), mas o limite e fino. Do mesmo modo, a revisao independente (G-06/G-05) foi negada em P-04-3b e P-05-3d por nao nomear atas nem documentos.
- P-02-1: a memoria dos SRI foi liberada (B-04 a B-07) embora a janela pedida terminasse antes de H0+36 s; tratei como condicao secundaria (R14).
- P-04-1a mapeado a AC-08 libera tambem H-09 (Resulta em); B-03 entregue em P-04-1c. A-14 nunca foi liberado (sem comparacao com radar junto com o dado do SRI 2).
- P-03-1c (alinhamento desligado na decolagem em simulacao) e P-04-1b (controle negativo em bancada) sem dado para nao deduzir resultado fora do oraculo.
- P-03-4b: D-05 liberado por pergunta informal sobre criterio de proteger umas variaveis e nao outras (conforme nota do ALVO-33).
- Custo de componentes ARTEFATO que na pratica eram analises de telemetria foi o informal (0,5d), pelo tipo declarado; nao alterou nenhuma rodada, pois o maior custo sempre vinha de outro componente.
- Nenhuma resposta, a meu ver, ultrapassou o oraculo.
FIM-ENCERRAMENTO
