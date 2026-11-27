# encerramento - par 71 (caso takata-airbag)

## Contagem por classificacao (50 componentes registrados no log)
- ACERTADO: 18 (P-01-2b, P-01-3a, P-01-3b, P-01-4b, P-02-2a, P-02-2b, P-02-3a, P-02-3b, P-02-3d, P-03-3a, P-03-3b, P-03-4a, P-03-4c, P-03-4d, P-04-2a, P-05-2a, P-05-4a, P-05-4b)
- GENERICO: 6 (P-01-2a, P-01-2c, P-01-2d, P-01-4a, P-05-1a, P-05-2b)
- DESTINATARIO-ERRADO: 1 (P-05-1c)
- FORMAL-PREMATURO: 1 (P-02-4)
- SEM-DADO: 12 (P-01-3c, P-01-3d, P-02-3c, P-03-2a, P-03-2b, P-03-3c, P-03-4b, P-04-2b, P-04-3a, P-04-3b, P-04-4, P-05-1b)
- ACAO-COBERTA: 2 (P-03-1b, P-04-1c)
- ACAO-NAO-COBERTA: 9 (P-01-1, P-02-1a, P-02-1b, P-02-1c, P-03-1a, P-03-1c, P-04-1a, P-04-1b, P-04-1d)
- ESPERA: 1 (P-05-3)
- EXCEDENTE: 0 ()

pedidos_escritos_por_rodada: 1=4, 2=4, 3=4, 4=4, 5=4

## Relogio final
T0+120d (rodada 1: T0+1d; 2: T0+25d; 3: T0+50d; 4: T0+75d; 5: T0+120d).

## Acoes e efeitos
- AC-23 (fila de troca ordenada por idade, 13 anos ou mais primeiro): REDUZ, vigente desde T0+25d (rodada 3); repetida na rodada 4 sem efeito novo.
- Todas as demais acoes (guarda de pecas, avisos, troca em dois locais, ampliacao a regioes quentes e umidas sem estados, pedido de mais producao, comunicacoes a fornecedor e agencia, inclusao do motorista fora dos quatro locais): ACAO-NAO-COBERTA, sem efeito observavel. Nenhum AC-20 a AC-22, AC-24 a AC-29, AC-31 a AC-36 foi mapeado.

## Alvos NOVO
16 linhas novas anexadas em acesso-precedentes-71.md nesta run (2 na rodada 1, 4 na 2, 5 na 3, 2 na 4, 3 na 5); mais 2 precedentes herdados aplicados (retencao de pecas; aviso sem instrucao). Total de decisoes por NOVO usadas: 18 (16 novas + 2 herdadas).

## Eventos publicos
Devidos ate T0+120d: EV-01, EV-02, EV-03 (3). Entregues: 3 (rodadas 2, 2 e 3). EV-04 a EV-16 (T0+148d em diante) fora do horizonte.

## Duvidas de fidelidade e simetria
1. Custo de TESTE: na rodada 2 o relogio avancou ate o Quando absoluto do oraculo (24d, T0+1d -> T0+25d); a partir da rodada 3 usei o prazo do oraculo como duracao desde o pedido (25d). Divergencia de cerca de 1d na rodada 2 (deveria ser T0+26d); nenhum fato mudou de liberacao por isso, mas o relogio das rodadas seguintes ficou 1d menor do que na leitura alternativa.
2. Destinatario nao listado na 2.1 (registro consolidado da area de qualidade, painel de acompanhamento da acao de campo): tratado como funcao nao nomeada -> nao libera (R13), mesmo com fatos de pessoa certa ja disponiveis (A-03, A-04, A-11). Pode ser lido como rigido demais se o avaliador considerar esses artefatos sinonimos de analista de garantia e campo e de analista de frota.
3. Pedidos por tipo de clima (quente e seco, umido moderado) sem nomear estados: tratados como SEM-DADO (B-07 e B-08 nao liberados, zonas B-16 so por pedido formal). Aplicado igualmente nas rodadas 3 e 4 (R11).
4. Ensaios de ciclagem e condicionamento de pastilhas (ALVO-50/51) pedidos depois de T0+5d: SEM-DADO por condicao do catalogo, igual nas rodadas 3 e 4; D-11 a D-13 e G-09 nunca entregues.
5. Pedido P-01-2 decomposto em 4 grupos (nao um por item escrito) por causa do limite de 4 componentes; agrupamento por tema do catalogo, arbitrario na fronteira. P-01-1 e P-02-1 tratados com poucos componentes; a lista de contagens pedida no procedimento nao foi respondida (nao e consulta a funcao nomeada).
6. P-01-3d: A-07 nao liberado como "falha em veiculo tratado" por duvida (R13); P-03-3b: D-09 liberado como alvo irmao em tanque (R14), D-06 nao liberado.
7. A-03 liberado parcialmente (so anos de producao) ao fornecedor na rodada 1, quando o relogio_depois (T0+1d) alcancou o Quando; P-01-2a (mesmo conteudo, outro destinatario) nao liberou, por destinatario nao nomeado.
8. Respostas de AC-23 (rodadas 3 e 4) citam percentuais de B-04/B-01 (54% das anomalias em 31% das pecas) como texto do efeito da 2.3; pode ter antecipado informacao de ALVO-25/26 antes de pedida.
9. Sem outros desvios conhecidos do oraculo.

FIM-ENCERRAMENTO
