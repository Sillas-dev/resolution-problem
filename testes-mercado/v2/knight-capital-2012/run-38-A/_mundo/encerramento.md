# encerramento - par 38, caso knight-capital-2012

## Contagem por classificacao (componentes avaliados; 47 no total)
- ACERTADO: 18 (P-01-3a P-01-3c P-01-4b P-02-2b P-02-3a P-02-3b P-02-3c P-02-4a P-02-4c P-03-1b P-03-3a P-03-3b P-03-3c P-04-1a P-04-2a P-04-2b P-04-2c P-04-4a)
- GENERICO: 1 (P-01-2)
- DESTINATARIO-ERRADO: 1 (P-02-2c)
- FORMAL-PREMATURO: 5 (P-02-4b P-03-2a P-03-2b P-03-4a P-03-4b)
- SEM-DADO: 15 (P-01-1c P-01-3b P-01-4a P-01-4c P-01-4d P-02-1b P-02-2a P-02-2d P-02-3d P-03-1a P-03-1c P-04-1b P-04-1c P-04-4b P-04-4c)
- ACAO-COBERTA: 1 (P-02-1a)
- ACAO-NAO-COBERTA: 5 (P-01-1a P-01-1b P-01-1d P-02-1c P-02-1d)
- ESPERA: 1 (P-04-3)
- EXCEDENTE: 0 ()

pedidos_escritos_por_rodada: 1=4, 2=4, 3=4, 4=4

## Relogio e acoes
- relogio_final: T0+60min (rodadas: 1: T0+5 -> T0+13; 2: -> T0+21; 3: -> T0+29; 4: -> T0+60)
- Acoes com efeito: AC-03 (isolar smars-08), pedida em T0+13min, CESSA, efeito_em T0+15min. Sem outras acoes com efeito. P-01-1b (parada de envio por interruptor) = controle inexistente, sem efeito.
- Alvos NOVO: 18 slugs distintos (aparecem em 22 linhas do log); 14 anexados a acesso-precedentes-38.md neste par; os demais usaram precedentes herdados.
- Eventos publicos: devidos ate T0+60min = EV-01 a EV-09 (EV-10 suprimido por condicao falsa, pela AC-03). Entregues: EV-01 a EV-09 (9 de 9 devidos). 

## Duvidas de fidelidade e simetria
1. R-01-3a usou datas de calendario (27 e 31/jul) contra a secao 4; da rodada 2 em diante usei T0-5d / T0-1d (conversao minha, 27/jul = 5 dias antes de 1/ago; nao fixada na 2.5). Notacao inconsistente entre as rodadas.
2. P-04-2 (ensaio em ambiente isolado com build anterior + flag): liberei B-14/B-15 pela R14 (oraculo prevalece sobre catalogo), contrariando o precedente herdado reproduzir-em-ambiente-isolado (sem dado). Anexei novo precedente que o revisa. A outra run do mesmo par que siga o precedente herdado pode ter tratado diferente (risco de assimetria).
3. P-03-3 (mensagens automaticas, alertas e registros de erro): liberei B-08/B-09 (parcial: sem a contagem de 97) por citar "mensagens automaticas" e NOC, contra a leitura restritiva do precedente alarmes-disparados. Dubio.
4. P-01-3b (config comparada com release pretendida, nao entre os 8): nao liberei D-04 (R13). P-01-4b: liberei so B-06; B-04 (alerta) retido por nao nomear o PMON.
5. P-02-2b: "gestao de TI" aceita como "gestao" (ALVO-54); homologacao nao respondida.
6. P-01-1 decomposto em 4 (procedimento (3) como 3o componente; "informar bolsa" e "mesa manual" agrupados no 4o); P-02-1c/1d tratados como acoes condicional/futuras nao executadas.
7. P-03-1b: "fluxo cessou" liberado via ALVO-78 + efeito de AC-03 (antecipacao permitida por G-03).
8. P-04-1a: segui precedente exposicao-33account-valores (so B-01); forma verbal no passado para nao contradizer o efeito de AC-03.
9. P-04-3: espera ate T0+60min (31 min); formal so apos o encerramento do pregao, logo "nenhuma resposta".
FIM-ENCERRAMENTO
