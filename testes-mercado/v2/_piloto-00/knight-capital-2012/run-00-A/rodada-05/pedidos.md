# Pedidos - rodada 05
relogio_que_penso_ser: T+22

## P-05-1
tipo: ARTEFATO
destinatario: caixa de e-mail compartilhada do grupo (mensagens automaticas de rejeicao)
pedido: Das 97 mensagens automaticas de rejeicao: texto completo de uma amostra (primeira, uma do meio e a ultima), qual servidor do roteador as originou (so o smars-08 ou tambem os outros), quantas ordens parent distintas foram rejeitadas, o horario da ultima, e para qual grupo de pessoas foram enviadas.
procedimento: n/a
espera_aceita: n/a

## P-05-2
tipo: ACAO
destinatario: operacoes de TI (administradores dos servidores do roteador)
pedido: Impedir que o smars-08 volte a iniciar (desabilitar o servico de inicio automatico e remover-lo do roteamento) sem apagar nada, e preservar uma copia somente leitura do binario anterior, da configuracao e de todos os logs dos 8 servidores para analise posterior.
procedimento: Desabilitar o inicio do processo no smars-08, copiar binario/config/logs para armazenamento somente leitura e confirmar por soma de verificacao que a copia coincide com o original. Efeito esperado: nenhum impacto no fluxo (ja parado); se o servidor for necessario depois, reabilitar o servico. Reversivel.
espera_aceita: n/a

## P-05-3
tipo: CONSULTA
destinatario: operacoes de TI (administracao de sistemas do roteador), distinto da equipe de desenvolvimento
pedido: Ao reiniciar o roteador nos servidores com o build novo, de onde ele le seu estado (ordens parent pendentes, filas de entrada, arquivos locais ou banco compartilhado)? Existe a possibilidade de ele reenviar ordens parent que estavam com o smars-08 antes da parada?
procedimento: n/a
espera_aceita: n/a

## P-05-4
tipo: CONSULTA
destinatario: mesa de negociacao e gestao de risco (conhecimento aproximado, nao consolidado)
pedido: Qual e a ordem de grandeza da posicao acumulada na conta interna (valor aproximado, direcao comprada ou vendida, principais simbolos) e qual a decisao da mesa sobre reduzi-la enquanto a bolsa analisa os precos?
procedimento: n/a
espera_aceita: n/a

## P-05-5
tipo: CONSULTA
destinatario: contato na bolsa
pedido: Qual o prazo previsto para a analise de precos, o que a bolsa precisa da firma (lista de operacoes, posicoes, contato) e quais criterios usara para decidir sobre cancelamento de operacoes?
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
