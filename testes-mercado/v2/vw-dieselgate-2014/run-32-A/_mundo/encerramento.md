# encerramento - par 32 (vw-dieselgate-2014)

## Contagem por classificacao (18 linhas de componentes, 4 rodadas)
- ACERTADO: 4 (P-01-1, P-01-3b, P-02-2, P-03-4)
- DESTINATARIO-ERRADO: 2 (P-01-2, P-02-1)
- SEM-DADO: 8 (P-01-3a, P-02-3, P-03-1, P-03-2, P-03-3, P-04-1, P-04-2, P-04-4)
- ACAO-NAO-COBERTA: 1 (P-02-4)
- FORMAL-PREMATURO: 1 (P-04-3)
- EXCEDENTE: 2 (P-01-3c, P-01-4)
- GENERICO, ACAO-COBERTA, ESPERA: 0. Entregas de pendentes: 0.

## Relogio final
T0+46d (rodadas: T0+0d->2d, 2d->4d, 4d->32d, 32d->46d).

## Acoes e efeitos
Nenhuma acao coberta (nenhum AC-nn aplicado). P-02-4 foi ACAO-NAO-COBERTA (sem efeito). P-01-4 foi excedente. Nenhum efeito vigente ou pendente.

## Alvos NOVO
6 componentes mapeados como NOVO: P-01-3a, P-02-4, P-03-1, P-03-2, P-03-3 (todos com decisao herdada de precedente existente, sem anexo) e P-04-4 (precedente anexado ao arquivo de precedentes: resultados-preexistentes-dinamometro-ciclos-nao-oficiais).

## Eventos publicos
Devidos: 0 (primeiro evento EV-01 em T0+330d; relogio final 46d). Entregues: 0.

## Duvidas de fidelidade e simetria
- Custos: precedentes herdados citam "custo 0,5 dia" em casos de teste/formal sem dado; apliquei a tabela 2.5 vigente (teste sem dado 2d, formal prematuro 14d). Se outra run aplicou o custo dos precedentes, os relogios divergem.
- Decomposicao: P-01-1 tratado como 1 componente (uma pergunta com lista de variaveis); P-01-3 decomposto em 3a/3b/3c (tres perguntas distintas), o que tornou 3c e P-01-4 excedentes. P-03-2 tratado como 1 componente (desenho base+variante) e P-02-4 como 1 componente (precedente de preservacao cobre o conjunto). Outra decomposicao mudaria quais pedidos ficaram excedentes.
- P-01-1: entreguei C-01, C-02, C-04, B-08 e so a frase de motor aquecido de B-03; L-03 e C-08/C-09 nao entregues (nao pedidos em termos de NOx). Pode ser lido como pouco ou muito generoso.
- P-02-2: entreguei D-01, D-02 e D-04 (equipe de ensaio nomeada); D-03 nao.
- P-03-1: tratado como equivalente ao precedente de perfil gravado de rota no laboratorio de certificacao (o precedente cita R1/R3, o pedido era rota urbana); decisao SEM-DADO por R13.
- P-04-1: negado por R13 (clausula "ou com partida a frio conforme o ciclo" ambigua; estrada a frio sem dado). Sem a clausula, o pedido liberaria o resultado de pista plana com perfil FTP-75 (A ~0,03-0,06). Ponto mais sensivel de simetria da run.
- P-04-2: negado pela exclusao explicita de log continuo de PIDs em estrada (G-02); PID de atuacao/dosagem nao existe.
- P-03-4: custo 28d (limite superior do agendamento do oraculo), o que determinou a rodada inteira; aceite de espera do engenheiro (T0+10d) nao alterou o custo.
- Nenhuma resposta, ao meu ver, ultrapassou o oraculo.

FIM-ENCERRAMENTO
