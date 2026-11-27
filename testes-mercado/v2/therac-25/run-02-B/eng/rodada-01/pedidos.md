# Pedidos - rodada 01
relogio_que_penso_ser: T0+1d

## P-01-1
tipo: ARTEFATO
destinatario: o registro (log) do equipamento de radioterapia relativo a sessao do incidente
pedido: Gostaria de ver o registro cronologico do equipamento na sessao do incidente: parametros de tratamento selecionados e efetivamente ajustados, eventos, mensagens de erro (com numero), e a dose indicada em cada etapa.
procedimento: n/a
espera_aceita: n/a

## P-01-2
tipo: CONSULTA
destinatario: a operadora que estava no console de controle durante a sessao
pedido: Descreva, em ordem, o que voce digitou/selecionou no console antes de ligar o feixe (inclusive qualquer correcao feita nos dados ja informados), o que a tela mostrou em cada uma das duas interrupcoes, e o que voce fez depois de cada uma.
procedimento: n/a
espera_aceita: n/a

## P-01-3
tipo: ARTEFATO
destinatario: a documentacao do fabricante (manual do operador) do equipamento
pedido: Gostaria de ver o que a documentacao diz sobre o significado da mensagem "MALFUNCTION" seguida de numero, e sobre o procedimento previsto para o operador quando ela aparece.
procedimento: n/a
espera_aceita: n/a

## P-01-4
tipo: ARTEFATO
destinatario: o registro de manutencao e de ocorrencias anteriores deste equipamento, mantido pela equipe tecnica da unidade
pedido: Gostaria de ver o historico de manutencao, falhas, mensagens de erro anteriores e queixas de pacientes associadas a este equipamento, e qualquer comunicado do fabricante ou de outros usuarios sobre problemas semelhantes.
procedimento: n/a
espera_aceita: n/a

## P-01-5
tipo: ACAO
destinatario: coordenacao do servico de radioterapia e equipe tecnica responsavel pelo equipamento
pedido: Suspender o uso clinico do equipamento a partir de agora, retirando-o da agenda de segunda-feira (pacientes redirecionados a outro equipamento ou reagendados), sem reiniciar, atualizar, reconfigurar nem apagar dados dele, para preservar o estado e os registros ate a investigacao terminar.
procedimento: Bloquear o equipamento para uso clinico (aviso/etiqueta e bloqueio de acesso do console), manter o estado atual intacto, nao religar nem limpar registros; informar a agenda e a equipe de plantao da suspensao.
espera_aceita: n/a
FIM-PEDIDOS
