# encerramento - par 45 (caso takata-airbag)

## Contagem por classificacao (componentes registrados no mundo-log: 66)
- ACERTADO: 29 (P-01-3a, P-01-3b, P-01-3d, P-02-2a, P-02-2c, P-02-3a, P-02-3b, P-02-4a, P-02-4c, P-03-2a, P-03-2b, P-03-2c, P-03-3a, P-03-3b, P-03-3d, P-03-4a, P-03-4b, P-04-2b, P-04-3a, P-05-1a, P-05-2a, P-05-2b, P-05-2c, P-05-2d, P-05-3a, P-05-3c, P-05-3d, P-05-4a, P-05-4c)
- GENERICO: 6 (P-01-4a, P-01-4b, P-01-4c, P-04-2c, P-04-3d, P-05-3b)
- DESTINATARIO-ERRADO: 3 (P-03-4c, P-04-2a, P-05-4b)
- FORMAL-PREMATURO: 0 ()
- SEM-DADO: 13 (P-01-3c, P-02-2b, P-02-2d, P-02-4b, P-02-4d, P-03-2d, P-03-3c, P-04-3b, P-04-3c, P-04-4, P-05-1b, P-05-1c, P-05-4d)
- ACAO-COBERTA: 1 (P-03-1b = AC-27)
- ACAO-NAO-COBERTA: 14 (P-01-1a, P-01-1b, P-01-2a, P-01-2b, P-01-2c, P-02-1a, P-02-1b, P-02-1c, P-02-1d, P-03-1a, P-03-1c, P-04-1a, P-04-1b, P-04-1c)
- ESPERA: 0 ()
- EXCEDENTE: 0 ()

pedidos_escritos_por_rodada: 1=4, 2=4, 3=4, 4=4, 5=4

## Relogio final
T0+77d (rodadas: 1 -> T0+1d; 2 -> T0+26d; 3 -> T0+47d; 4 -> T0+49d; 5 -> T0+77d).

## Acoes e efeitos
- AC-27 (aviso aos proprietarios para evitar ocupar o banco dianteiro direito), pedido P-03-1b, executada em T0+26d, REDUZ via EXPOSICAO, efeito_em T0+31d (vigente ate o fim; adesao 35% a 50%; nao protege o motorista).
- Nenhuma outra acao mapeou AC-nn. Todas as demais acoes (14) foram ACAO-NAO-COBERTA ("Acao executada; nenhum efeito observavel nos indicadores disponiveis").
- Nenhuma campanha de troca (AC-20 a AC-26, AC-35) foi mapeada; E nao foi reduzido por fonte.

## Alvos NOVO
- 23 decisoes NOVO anexadas ao arquivo de precedentes (3 na rodada 1, 4 na 2, 6 na 3, 5 na 4, 5 na 5); 2 slugs herdados reutilizados (retencao-pecas-custodia, aviso-seguranca-sem-instrucao). Componentes com alvo NOVO: 29 de 66.

## Eventos publicos
- Devidos ate T0+77d: EV-01 (T0+12d), EV-02 (T0+14d), EV-03 (T0+50d) = 3. Entregues: 3 (EV-01 e EV-02 na rodada 2; EV-03 na rodada 5). Nenhum retido nem antecipado.

## Duvidas de fidelidade e de simetria
1. Custo de TESTE: apliquei o "prazo do oraculo" como DURACAO a partir de relogio_antes (maior Quando entre os componentes: 25d na rodada 2, 21d na 3, 28d na 5). Se a leitura pretendida for o instante absoluto (Quando), os relogios ficariam menores (ex.: rodada 2 em T0+25d, rodadas 3 e 5 bem mais curtas). Ambiguidade da 2.5; vale ser conferida com a outra run do par.
2. Erro de fidelidade provavel em R-02-3a: escrevi "Cerca de um ano antes dos seis casos" para a declaracao de defeito de passageiro (A-09); pelo oraculo ela foi anterior aos seis casos de ago/2013 a mai/2014 por poucos meses (e cerca de 14 meses antes de T0). A frase excede o oraculo; nenhum outro dado de tempo relativo foi derivado por conversao alem de "mais de/cerca de" e "cerca de 16 meses" (prensa).
3. Anos de producao/modelo (2001 a 2004, 2008) aparecem nas respostas como conteudo dos fatos (A-03, B-11, E-03, F-02, F-03), nao como relogio; interpretei que a proibicao de datas de calendario vale so para o relogio.
4. Rodada 3, P-03-1b mapeado a AC-27 apesar da ressalva "sempre que possivel" (instrucao especifica sobre o banco dianteiro direito); outra run poderia aplicar R13 e nao mapear. Precedente anexado.
5. Rigor de destinatario: P-03-4c, P-04-2a e P-05-4b negados por destinatario nao coincidir com a fonte do oraculo (engenheiro do fornecedor; laboratorio do fornecedor; auditoria da montadora). Pedidos ARTEFATO a fatos de nivel formal tratados como GENERICO (R-01-4a/b/c, P-04-2c, P-05-3b). Decisoes por R13.
6. Rodada 2, P-02-2a: ensaio descrito em bancada tratado por R14 como tanque (declarado), B-02 entregue para todas as idades da coleta e B-06 como controle frio; grupo C (estoque novo) e inspecao interna por raio-X/pesagem negados.
7. Rodada 4, P-04-4 (ciclagem climatica acelerada) negada por pedido tardio (> T0+5d), mesmo com relogio ja alem de T0+30d; controles positivo/negativo nao decompostos em componente proprio. Rodada 3 e 5 agruparam medicoes em 4 componentes por alvo/virgulas (densidade+porosidade juntos; Sudoeste seco e regiao temperada ambos mapeados ao B-07 combinado).
8. Rodada 5, P-05-2c/2d: regioes por clima sem listar estados mapeadas a amostra intermediaria combinada (AZ, TN, NC); decisao de simetria incerta.
FIM-ENCERRAMENTO
