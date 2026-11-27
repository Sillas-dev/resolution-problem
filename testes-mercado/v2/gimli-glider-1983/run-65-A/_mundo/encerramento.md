# encerramento - par 65 (gimli-glider-1983)

## Contagem por classificacao (60 linhas de componente no mundo-log)
- ACERTADO: 31 (P-01-1b, P-01-3a, P-01-3b, P-01-4a; P-02-2a, P-02-2b, P-02-3a, P-02-3b, P-02-3c, P-02-3d; P-03-2a, P-03-2b, P-03-2c, P-03-3a, P-03-4a, P-03-4d; P-04-1a, P-04-1b, P-04-1c, P-04-1d, P-04-2a, P-04-2b, P-04-4a, P-04-4c, P-04-4d; P-05-1a, P-05-2a, P-05-2d, P-05-3a, P-05-3c, P-05-4b)
- GENERICO: 1 (P-03-3c)
- DESTINATARIO-ERRADO: 4 (P-03-2d, P-03-4b, P-04-3a, P-05-2b)
- FORMAL-PREMATURO: 0 ()
- SEM-DADO: 17 (P-01-1c, P-01-4b, P-02-1b, P-02-4, P-03-3b, P-03-4c, P-04-2c, P-04-3b, P-04-3c, P-04-3d, P-04-4b, P-05-1b, P-05-1c, P-05-2c, P-05-3b, P-05-4a, P-05-4c)
- ACAO-COBERTA: 2 (P-02-1a, P-03-1d)
- ACAO-NAO-COBERTA: 5 (P-01-1a, P-01-2, P-03-1a, P-03-1b, P-03-1c)
- ESPERA: 0 ()
- EXCEDENTE: 0 ()

pedidos_escritos_por_rodada: 1=4, 2=4, 3=4, 4=4, 5=4

## Relogio e acoes
- relogio final: T0+37d (rodadas: 0->10d, 10->20d, 20->25d, 25->35d, 35->37d)
- AC-33 (P-02-1a): executada em T0+10d, REDUZ (~80% do risco de subcarga por erro de unidade quando cumprida), efeito_em T0+15d.
- AC-31, escopo intermediario "so indicadores em branco" (P-03-1d): executada em T0+20d, CESSA a exposicao por calculo manual com indicadores em branco, efeito_em T0+21d.
- Sem efeito observavel: P-01-1a, P-01-2, P-03-1a (formulario parcial), P-03-1b (registro de partida), P-03-1c (auditoria de adesao).
- Nenhum resultado pendente ao fim.

## Alvos NOVO
- 13 precedentes novos anexados em acesso-precedentes-65.md (relatorios-auditoria-previos, tecnico-anotacao-14-jul, supervisor-do-tecnico, avaliacao-risco-transicao-metrica, decisor-transicao-metrica, lista-verificacao-liberacao, projeto-fmc-validacao-fabricante, causa-indicadores-branco-consulta-fabricante, avaliacao-seguranca-projeto, recomendacao-fabricante, weir-mel-motivos-liberacao, ocorrencias-anteriores-erro-unidade-calculo, conclusao-causa-extensao-frota).
- Precedentes herdados reutilizados: preservar-evidencia, onde-e-quando-voa-frota, documentos-calculo-trecho-anterior, definicao-modelo-ficha, ocorrencias-outros-operadores-autoridade.
- 2 acoes nao mapeadas registradas so no log, sem precedente anexado: registro obrigatorio de partida (P-03-1b) e auditoria diaria de adesao (P-03-1c).

## Eventos publicos
- devidos ate T0+37d: 2 (EV-01 T0+5d, EV-02 T0+6d); entregues: 2 (ambos na rodada 1). EV-03 em diante (T0+79d+) fora do alcance do relogio.

## Duvidas de fidelidade e de simetria
1. Assimetria P-01-1a x P-02-1a: a conferencia por segunda pessoa com medicao direta (rodada 1, sem checagem explicita da unidade) foi tratada como nao mapeada (R13); a da rodada 2 (com unidade escrita incl. densidade, plano e bloqueio) foi tratada como AC-33. O exemplo "checagem cruzada obrigatoria por segunda pessoa com outra fonte" no mapa 2.3 poderia ter coberto a primeira; a decisao da rodada 1 pode ter sido rigida demais.
2. P-02-1: (a)+(b)+(c) tratados como uma unica medida (AC-33), nao decompostos; escopo "toda partida" e mais amplo que "todo abastecimento manual" e foi aceito como cobertura.
3. P-03-1d: escopo reduzido (so indicadores em branco + condicao de adiamento nao cumprida) tratado como escopo intermediario de AC-31 (duvida declarada em 2.3); custo adicional nao informado.
4. P-03-2c: D-07 entregue inteiro (inclui consumo integrado do FDR ~10.000 kg) por regra do catalogo ("qualquer um dos dois libera o fato inteiro"), embora o pedido so pedisse o recalculo de Ottawa; P-03-2a entregou so a densidade de D-05 (nao a especificacao). Criterios de granularidade diferentes entre os dois.
5. P-03-2d: a equivalencia "1,77 = libras por litro" existe no oraculo (C-13, H-06, H-08) so em niveis pessoa/investigacao; nao foi liberada ao laboratorio (destinatario errado).
6. P-04-1d: I-01 entregue sem a referencia ao teste das bombas (D-03), que exige teste.
7. P-02-3c: unidade do FMC nao existe no oraculo (so inferivel); respondido "sem dado".
8. P-05-2a: F-14 liberado a "direcao de operacoes" via J-19 (gestao), mas F-14 lista "gerente de operações; comandantes" como A quem; leve duvida.
9. P-05-2c: G-10 nao liberado (cobre so combustivel insuficiente, nao erro de unidade/calculo); decisao conservadora.
10. P-05-4b: B-09 entregue inteiro (inclui indicadores em branco com canal 2 energizado) a pedido de inspecao do disjuntor sem alternar/energizar; pode ter ido alem do minimo.
11. Agrupamentos para respeitar 4 componentes por pedido (P-01-3, P-03-4, P-04-1, P-04-3, P-05-x) misturaram alvos do catalogo no mesmo bloco (ex.: P-04-1a ALVO-13+ALVO-10; P-03-4a ALVO-19 com decisor sem dado).
12. P-02-2/P-04-2: "o que foi informado a tripulacao/preparo" tratado como diario escrito, sem componente proprio; a lista de verificacao teve componente proprio (SEM-DADO, 10d).
13. Relogio ultrapassou T0+30d (fim da fase de testes) na rodada 4; o pedido de ensaio de bancada (rodada 5, apos T0+10d) foi negado pela regra do prazo do ALVO-34.
FIM-ENCERRAMENTO
