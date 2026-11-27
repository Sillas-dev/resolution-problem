# Encerramento - par 31, therac-25
relogio_final: T0+17,5d (rodada 4 custou 14d por pedido FORMAL ao fabricante)

## Contagem por classificacao (18 componentes)
- ACERTADO: 8 (P-01-2, P-01-3, P-01-4, P-02-2, P-03-3a, P-03-3b, P-04-1, P-04-3)
- ACAO-COBERTA: 5 (P-01-1 AC-91; P-02-3a AC-04; P-02-3b AC-01; P-03-1 AC-02; P-04-2 AC-04)
- ACAO-NAO-COBERTA: 2 (P-02-1, P-03-2; conduta clinica sem H/M)
- EXCEDENTE: 2 (P-02-4, P-03-4; 5o componente apos decomposicao)
- SEM-DADO: 1 (P-04-4)
- GENERICO, DESTINATARIO-ERRADO, FORMAL-PREMATURO, ESPERA: 0

## Acoes e efeitos
- AC-91 (T0+1d) CESSA: maquina bloqueada pelo hospital; sem uso clinico.
- AC-04 + AC-05 (rodada 2 e rodada 4): falha reproduzida em parte das tentativas, camara ~800 rads saturada.
- AC-01 (rodada 2) controle normal; AC-02/AC-13 (rodada 3) ritmo lento sem falha.
- AC-92 e AC-15 nunca executadas; EV-01/EV-02 com condicao falsa.

## NOVO
- Componentes com alvo NOVO: 2 (P-02-1, P-03-2, mesmo slug reavaliacao-clinica-medico-hoje). Precedentes anexados: 2 (alteracoes-software-config-historico, reavaliacao-clinica-medico-hoje).

## Eventos publicos
- Devidos: 0. Entregues: 0. (EV-01 T0+21d fora do relogio final.)

## Duvidas de fidelidade / simetria
- Decomposicao (R6) inconsistente por natureza: P-01-3 (narrativa unica) tratado como 1 componente e P-02-3 (ensaio + controle) e P-03-3 (duas perguntas) como 2. Dois pedidos formais ficaram EXCEDENTES por essa decomposicao.
- P-01-2: liberei D-06, A-04, A-05, A-01 pelos itens citados no pedido (copia de log); G-02 nao liberado. Pode ser tido por generoso.
- P-04-1: pedido tipo FORMAL com fato de nivel "pessoa certa" (I-03): tratado pelo conteudo, custo 14d de formal. Interpretacao do custo discutivel.
- P-02-3a/P-04-2: instrumento independente nao especificado mapeado a AC-05 (camara padrao, ~800 rads); parada no primeiro anomalo declarada no P-02-3 nao alterou a resposta.
- P-04-4: C-03 nao liberado (pedido era procedimento escrito, nao treinamento do fabricante), por duvida.
- P-02-2: conteudo atual da tela sem fato no oraculo; respondido "nao ha dado" + 2a frase de D-05.
FIM-ENCERRAMENTO
