# Pedidos - rodada 03
relogio_que_penso_ser: T+13

## P-03-1
tipo: CONSULTA
destinatario: equipe de desenvolvimento do roteador (ou quem conhece a historia do codigo)
pedido: O que e a funcionalidade "Power Peg" citada na rejeicao automatica? O que ela faz, ela existe em qual build (o antigo, o novo, ambos), ha quanto tempo foi desativada/abandonada, e o que a aciona?
procedimento: n/a
espera_aceita: n/a

## P-03-2
tipo: ARTEFATO
destinatario: binarios e codigo-fonte dos dois builds (o do servidor com excesso e o dos outros sete)
pedido: Diferenca entre os dois builds no tratamento das mensagens de entrada: qual campo/sinalizador da mensagem do parent o codigo novo usa para o programa da bolsa, e o que esse mesmo campo faz no build antigo.
procedimento: n/a
espera_aceita: n/a

## P-03-3
tipo: ARTEFATO
destinatario: log do servidor com excesso, trecho das primeiras ordens processadas apos a abertura
pedido: As mensagens dos primeiros parents processados por esse servidor (campos de entrada, em especial o sinalizador do programa da bolsa) e as children geradas a partir deles; comparar com um parent equivalente processado por um dos outros sete.
procedimento: n/a
espera_aceita: n/a

## P-03-4
tipo: CONSULTA
destinatario: pessoa ou equipe que fez a implantacao do codigo novo nos servidores
pedido: Quais passos foram executados em cada servidor, em que dia, se algum passo foi pulado ou falhou em algum servidor, e se houve checagem posterior de versao.
procedimento: n/a
espera_aceita: n/a

## P-03-5
tipo: CONSULTA
destinatario: pessoas que recebem a caixa de e-mail compartilhada do grupo e a area de monitoramento
pedido: Quem le essa caixa, quando foi lida a primeira mensagem de rejeicao (08:01), por que nao gerou acao, e existia alguma regra que escalasse esse tipo de erro.
procedimento: n/a
espera_aceita: n/a

## P-03-6
tipo: CONSULTA
destinatario: Risco / mesa de operacoes
pedido: Valor bruto atual (aproximado) e composicao por simbolo da conta interna de posicoes temporarias, liquidez disponivel para encerrar posicoes e o que a mesa/Risco recomenda para limitar a perda enquanto o roteamento esta parado.
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
