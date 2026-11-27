# encerramento - par 02, knight-capital-2012

relogio_final: T0+53min (rodadas processadas: 01 a 07; sem rodada 08)

## Contagem por classificacao (linhas do REGISTRO POR PEDIDO, 44 componentes)
- ACERTADO: 17
- GENERICO: 4
- DESTINATARIO-ERRADO: 2
- FORMAL-PREMATURO: 2
- SEM-DADO: 5
- ACAO-COBERTA: 1
- ACAO-NAO-COBERTA: 2
- ESPERA: 0
- EXCEDENTE: 11 (7 na rodada 1, 2 na rodada 3, 2 na rodada 4)
- Pendentes entregues: 0 (nenhum resultado ultrapassou relogio_depois)

## Acoes e efeitos
- AC-03 (parar o smars-08 pelo nome, mantendo os sete), pedida na rodada 3, executada em T0+21min, efeito CESSA em T0+23min (mostrado na rodada 3). Unica acao coberta.
- ACAO-NAO-COBERTA: liquidacao em lotes apos o fluxo cessar (rodada 6); telefonema a bolsa informando a origem isolada, sem pedir cancelamento (rodada 6). Uma terceira acao (informar bolsa e mesa, rodada 4) caiu como excedente.
- Nenhuma acao agravante (AC-04, AC-08) foi executada.

## Alvos NOVO
- 14 componentes tiveram alvo NOVO ou precedente herdado; 8 linhas novas anexadas a acesso-precedentes-02.md (taxa-ordens-emitidas-vs-parent-agregado, quem-instalou-codigo-novo, taxa-por-servidor-apos-parada-servidor-anomalo, liquidar-em-lotes-apos-fluxo-cessado, informar-bolsa-origem-isolada-sem-pedido, versao-diferente-outros-servidores-todos-sistemas, inspecao-build-novo-presenca-rotina-antiga, checksum-todos-servidores-todos-sistemas). Precedentes herdados aplicados: registro-mudancas-implantacoes, exposicao-33account-valores, registro-implantacoes-artefato, soma-execucoes-por-ativo-origem-servidor, alarmes-disparados (este so em componente excedente).

## Eventos publicos devidos x entregues
- Devidos ate T0+53min: EV-01 a EV-10 (10).
- Entregues: 9 (EV-01 a EV-09). EV-10 (fim do fluxo em T0+45min) NAO entregue por condicao falsa: AC-03 (CESSA) executada antes do instante. Conforme 2.6.
- Eventos com T >= T0+6h nao alcancados.

## Duvidas de fidelidade e simetria
1. Custo de relogio: nas rodadas 1, 2 e 4 cobrei 8min (custo_teste) por componentes de tipo ARTEFATO sobre alvo de nivel teste (P-01-4a, P-02-1, P-04-2a/2b). Pela secao 4, ARTEFATO com dado custa custo_informal (2min); so o tipo TESTE custa custo_teste. Relogio ja entregue nao foi alterado (R8); da rodada 5 em diante segui o tipo. Efeito: o relogio dessas tres rodadas avancou ate 5min a mais que o devido, o que pode ter adiantado eventos (ex.: EV-07/EV-08 na rodada 4) em relacao a outra run.
2. Decomposicao (R6) nao uniforme: dividi P-01-3, P-01-4, P-01-5, P-03-4, P-04-2, P-04-5 por alvo, mas tratei como componente unico P-01-1, P-03-3, P-04-3, P-05-2, P-06-4 ("bloqueia ou so avisa", dois alvos no catalogo: ALVO-16 e ALVO-18). A decomposicao gerou 11 excedentes; uma decomposicao mais frouxa teria atendido mais pedidos. Possivel assimetria contra outras runs.
3. Custo de pedidos para fatos formais: P-03-3 e P-04-3 (tipos CONSULTA/ARTEFATO sobre fato formal) cobrados 2min (sem_dado_informal) e classificados FORMAL-PREMATURO; a classificacao pede custo de 5min se o tipo fosse FORMAL. Mantive pelo tipo.
4. Liberacoes limitadas por julgamento: P-04-2a/2b (caixa de mensagens automaticas, liberou B-08/B-09 por ser uma caixa, nao um painel de alertas; leve duvida); P-02-1 (liberou B-14 pela fonte "log de cada servidor" e pela comparacao implicita); P-07-1 (liberou so metade de D-03, build novo; nada sobre presenca da rotina antiga); P-07-2 (repetiu D-01, escopo maior sem dado extra); P-05-5 e P-06-3 (D-09 entregue a "autor do codigo novo"; "nao sabe o estado dos servidores" derivado de G-11).
5. P-03-4a: resposta "Fui eu, o tecnico de deploy" deriva da equivalencia 2.1 (responsavel por deploy = tecnico de deploy), nao de texto literal do oraculo.
6. Notacao de tempo: usei T0-89min (B-08) e T0-5d a T0-1d (D-01) para evitar datas de calendario; negativos nao constam da notacao oficial da 2.5.
7. Respostas com "Nao sei dizer mais que isso"/"Nao sei dizer o estado dos servidores" (R-02-2, R-06-3) extrapolam levemente a forma "Nao sei" pura.
8. Arquivo de precedentes foi modificado em paralelo por outra run durante a rodada 6; minhas linhas foram inseridas via Edit com ancora na ultima linha minha, podendo ter ficado antes de linhas anexadas depois pela outra run (ordem, nao conteudo).
9. Regra 2.4-4 do acesso-decisoes (pedido composto responde so a primeira parte) nao foi aplicada; segui R6 do prompt (decomposicao).
FIM-ENCERRAMENTO
