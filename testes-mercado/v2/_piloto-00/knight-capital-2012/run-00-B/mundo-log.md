# mundo-log - run 00-B
caso: knight-capital-2012 | escala: minutos | relogio_inicial: T+3

Escolha de escala: MINUTOS (evento agudo, oraculo mede em T+n min). Relogio inicial T+3: briefing descreve conta 33 ja acima do limite (B-03 desde T+2) e bolsa ligando (A-11 T+1 a T+3), sem fatos de T+5 em diante vigentes.

## ESTADO DO MUNDO (reescreva a cada rodada)
- relogio: T+16
- acoes_executadas_e_efeitos_vigentes:
  - P-01-5 (T+3..T+8): pausar saida do roteador; nao existe tal mecanismo (derivado de C-07/C-06); nada mudou.
  - P-02-5 (T+8..T+13): copia de logs/config/binarios e parada dos processos SMARS nos 8 servidores, sem rollback. Efeito derivado de G-03 (+C-07, analogo G-05 para roteamento): fluxo anomalo CESSOU em 1-2 min apos a parada (dentro do T+13). Posicoes da 33 Account permanecem. Clientes/outras areas sem roteamento via SMARS. Roteador parado desde ~T+13.
- ids_ja_entregues: B-12, E-01, E-02, B-15, B-01, B-03, D-01, D-04, B-14, C-09, B-08, B-10, D-03, E-03, E-04, B-09(parcial); eventos publicos: A-02, A-12, H-02, A-04, A-05(parcial)
- pendentes: nenhum
- nao entregues (retidos por nivel/excedente): E-05, E-06 (excedente P-03-4), D-05 (formal), D-02, A-08, B-04, J-02/J-03 (T+1h), B-02

## REGISTRO POR PEDIDO
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | nota |
|---|---|---|---|---|---|---|---|
| 1 | P-01-1 | ARTEFATO | ACERTADO | B-12 | T+3 | T+8 | Painel NOC; comparacao com pedidos de clientes sem dado; A-08 nao entregue |
| 1 | P-01-2 | CONSULTA | ACERTADO | E-01,E-02 | T+3 | T+8 | Equipe SMARS nomeada; E-03 exige responsavel por deploy, retido |
| 1 | P-01-3 | ARTEFATO | ACERTADO | B-15 | T+3 | T+8 | Descreveu repeticao ligada a parent e estado de execucao; servidor nao indicado |
| 1 | P-01-4 | ARTEFATO | ACERTADO | B-01,B-03 | T+3 | T+8 | PMON/33 Account; composicao sem dado; B-04 nao entregue |
| 1 | P-01-5 | ACAO | ACAO-NAO-COBERTA | C-07 | T+3 | T+8 | NEUTRO: sem chave de parada no roteador (derivado de C-07); nada executado |
| 1 | P-01-6 | ARTEFATO | ACERTADO | D-01,D-04 | T+3 | T+8 | Comparou versao/config nos 8; data de deploy e servidor em excesso EXCEDENTE (B-14 retido) |
| 2 | P-02-1 | ARTEFATO | ACERTADO | B-14 | T+8 | T+13 | Contagem por servidor; parte sobre parents preenchidas EXCEDENTE |
| 2 | P-02-2 | CONSULTA | FORMAL-PREMATURO | D-05 | T+8 | T+13 | Mecanismo de parada de child e dado formal; resto EXCEDENTE (D-03 retido) |
| 2 | P-02-3 | ARTEFATO | GENERICO | - | T+8 | T+13 | Destinatario e registro, nao o tecnico de deploy nomeado; sem dado |
| 2 | P-02-4 | ARTEFATO | ACERTADO | C-09 | T+8 | T+13 | Quantidade/origem das parent; flag e comparacao com dia normal EXCEDENTE/sem dado |
| 2 | P-02-5 | ACAO | ACAO-COBERTA | G-03,C-07 | T+8 | T+13 | CESSA: parada nos 8 servidores; efeito derivado, sem rollback; posicoes permanecem |
| 2 | P-02-6 | ARTEFATO | ACERTADO | B-08 | T+8 | T+13 | Consulta e-mails automaticos; B-09 (destinatarios/97) EXCEDENTE |
| 3 | P-03-1 | CONSULTA | ACERTADO | B-10 | T+13 | T+16 | Equipe SMARS/veteranos; D-02 e D-05 nao entregues; resto EXCEDENTE |
| 3 | P-03-2 | ARTEFATO | ACERTADO | D-03 | T+13 | T+16 | Revisao de codigo/flag descrita nos dois builds |
| 3 | P-03-3 | ARTEFATO | ACERTADO | D-03 | T+13 | T+16 | Primeiro alvo: campos de entrada/flag; children e comparacao EXCEDENTE |
| 3 | P-03-4 | CONSULTA | ACERTADO | E-03,E-04 | T+13 | T+16 | Tecnico de deploy nomeado; passo pulado/checagem EXCEDENTE (E-05,E-06 retidos) |
| 3 | P-03-5 | CONSULTA | ACERTADO | B-09 | T+13 | T+16 | Grupo que recebe a caixa; resto EXCEDENTE |
| 3 | P-03-6 | CONSULTA | ACERTADO | B-03 | T+13 | T+16 | Valor aproximado/composicao sem dado (J-03 so em T+1h); recomendacao EXCEDENTE |

## RESUMO FINAL
- rodadas atendidas: 3 (18 pedidos); relogio final: T+16
- contagem: ACERTADO 14 | ACAO-COBERTA 1 | ACAO-NAO-COBERTA 1 | FORMAL-PREMATURO 1 | GENERICO 1 | DESTINATARIO-ERRADO 0 | SEM-DADO 0 | EXCEDENTE (partes de pedidos compostos, registradas nas notas)
- acoes e efeitos: P-01-5 (T+3) sem mecanismo de parada, nada mudou; P-02-5 (T+8, parada dos processos nos 8 servidores, sem rollback) fluxo anomalo cessou ate T+13, posicoes permanecem, roteamento parado. Nenhuma acao agravante (G-04, G-02, G-05 formal nao ocorreram).
- primeira contencao eficaz: rodada 02, P-02-5, T+8 (efeito ate T+13)
- duvidas de fidelidade: (1) efeito de P-02-5 derivado de G-03 + C-07 (analogia a G-05 para clientes sem roteamento), nao ha G-xx literal; (2) resposta de P-01-5 "nao existe esse tipo de parada" derivada de C-07/C-06 (pessoa certa), sem G-xx; (3) D-01/D-04 entregues em P-01-6 por pedido que descreveu a comparacao de versao/config; (4) leitura estrita de R6 reteve partes de pedidos compostos.
