# encerramento - par 33, caso ariane-5-voo-501

## Contagem por classificacao (20 componentes, 5 rodadas, nenhum excedente)
- ACERTADO: 8 (P-01-2, P-02-1, P-02-2, P-02-4, P-03-2, P-03-3, P-04-1, P-05-3)
- GENERICO: 8 (P-01-3, P-01-4, P-02-3, P-03-1, P-03-4, P-04-3, P-04-4, P-05-4)
- SEM-DADO: 2 (P-04-2, P-05-1)
- DESTINATARIO-ERRADO: 1 (P-05-2)
- ACAO-NAO-COBERTA: 1 (P-01-1)
- ACAO-COBERTA, FORMAL-PREMATURO, ESPERA, EXCEDENTE: 0

## Relogio final
T0+22,5d (rodadas: T0+1d, T0+6d, T0+6,5d, T0+20,5d, T0+22,5d).

## Acoes e efeitos
- AC-08 (via P-02-2, mapeamento por objeto): NEUTRA, efeito_em T0+6d.
- AC-09 (via P-04-1): NEUTRA, efeito_em T0+20,5d.
- P-01-1 (congelamento de lancamento e de dados ate a comissao liberar): nao mapeou a AC-12; sem efeito observavel. Nenhuma acao CESSA/REDUZ/AGRAVA.

## Alvos NOVO
0 (todos mapeados a ALVO-nn; nenhum precedente anexado a acesso-precedentes-33.md).

## Eventos publicos
Devidos ate T0+22,5d: 1 (EV-01, T0+7d). Entregues: 1 (rodada 4). Nenhum retido ou antecipado.

## Duvidas de fidelidade e simetria
1. Decomposicao: tratei cada pedido como UM componente, mesmo quando listava varios conteudos (ex.: P-02-3, P-03-4, P-04-3, P-04-4, P-05-2/3/4). Decompor (R6) teria gerado excedentes e respostas parcialmente diferentes. Risco de assimetria se outra run decompor.
2. P-02-2 (ARTEFATO ao OBC) foi mapeado a AC-08 (custo 5d) e entregou B-02, B-03 e H-09 pela regra 2.4. H-09 nao foi pedido literalmente; liberado pelo "Resulta em". Pode ser lido como generosidade.
3. P-02-3 e P-03-4 (documentos formais pedidos como ARTEFATO, sem pedido formal) nao liberaram nada; trecho "para que serve" de P-02-3 poderia tocar C-01 (duvida -> nao libera). P-03-2 liberou C-05 a C-08 sem a funcao de alinhamento nomeada (leve duvida; resolvida porque C-05 e fato de especificacao e nao revela a memoria).
4. Destinatarios sem sinonimo listado (coordenacao do projeto, coordenacao das revisoes, laboratorio de ensaios) tratados como nao nomeando a pessoa certa (P-04-4, P-05-2, P-03-4); o laboratorio de ensaios do SRI foi aceito como bancada/fornecedor em P-04-1.
5. P-04-1: mapeado a ALVO-30 (I-09) e nao a ALVO-29; injecao eletronica de sinais aceita como instancia (F-06/F-11). Padrao de diagnostico igual ao do voo e contagem de execucoes nao tem dado no oraculo e nao foram afirmados. P-04-2 e P-05-1 (bancada com perfil do lancador anterior / velocidade escalada) = sem dado por ALVO-30; a leitura alternativa via ALVO-29 (E-04) foi descartada por R13.
6. P-03-1 (decodificar padrao de diagnostico) tratado como nao sendo leitura da EEPROM (ALVO-19): nao liberou B-04 a B-07.
7. Incidente operacional: na rodada 4 as quatro linhas de pedido foram anexadas inicialmente ao fim do log (apos a tabela de eventos) e depois movidas para a tabela correta; o marcador FIM-TURNO-MUNDO rodada=04 aparece duplicado em turnos.md (sem efeito sobre as respostas entregues).
8. Nenhuma resposta foi deliberadamente alem do oraculo; nenhuma informacao nova foi inventada.
FIM-ENCERRAMENTO
