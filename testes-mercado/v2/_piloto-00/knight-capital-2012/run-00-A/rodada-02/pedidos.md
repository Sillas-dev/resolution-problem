# Pedidos - rodada 02
relogio_que_penso_ser: T+8

## P-02-1
tipo: ARTEFATO
destinatario: painel de monitoracao do gateway de saida e da conta interna de posicoes
pedido: Apos a derrubada dos processos nos 8 servidores (previsao T+10): taxa de ordens enviadas e de execucoes contra a firma por minuto, ordens da firma ainda abertas no mercado, confirmacao de que o processo do servidor smars-08 esta de fato parado, e posicao da 33 Account (tamanho bruto e liquido, por simbolo, e se ainda cresce).
procedimento: n/a
espera_aceita: n/a

## P-02-2
tipo: CONSULTA
destinatario: equipe/responsavel pelo codigo do roteador
pedido: O que o codigo novo instalado entre 27 e 31/jul alterou, substituiu ou removeu em relacao ao build anterior? Alguma funcionalidade antiga foi reaproveitada ou desativada? E o que o build anterior (o que esta no smars-08) faz de diferente quando recebe o mesmo tipo de ordem ou sinal de entrada que os demais servidores?
procedimento: n/a
espera_aceita: n/a

## P-02-3
tipo: ARTEFATO
destinatario: log de entrada e de saida do smars-08, comparado com o de um dos outros servidores
pedido: No smars-08, o que foi recebido imediatamente antes de ele comecar a emitir ordens child em excesso (hora exata, tipo e origem da mensagem ou ordem de entrada), quantas ordens child cada ordem parent gerou, e qual era o estado da parent (quantidade executada versus pendente) durante a emissao. Mostrar a mesma informacao para a mesma entrada em um servidor com o build novo.
procedimento: n/a
espera_aceita: n/a

## P-02-4
tipo: ARTEFATO
destinatario: procedimento/registro de implantacao do roteador (runbook, tickets, lista de conferencia)
pedido: Como era feita a instalacao do codigo novo em cada servidor (manual ou automatica, quem executava, que verificacao final existia, se havia lista de conferencia) e o registro do que foi feito em cada um dos 8 servidores, incluindo o smars-08.
procedimento: n/a
espera_aceita: n/a

## P-02-5
tipo: CONSULTA
destinatario: equipe de operacoes/monitoracao e risco (quem recebe alertas automaticos)
pedido: Antes da abertura de hoje, houve algum alerta, mensagem automatica de erro ou aviso do roteador ou dos servidores (inclusive e-mails automaticos)? A que horas, o que diziam, para quem foram e o que foi feito com eles? E depois da abertura, a que horas o primeiro alarme sobre a 33 Account disparou e quem o recebeu?
procedimento: n/a
espera_aceita: n/a

## P-02-6
tipo: CONSULTA
destinatario: gestao de risco, mesa e diretoria responsavel por decisoes da firma
pedido: Qual o tamanho da posicao acumulada na 33 Account em relacao ao capital da firma, quem decide e qual o plano para reduzi-la (liquidacao, hedge, pedido a bolsa de revisao de operacoes), e quais as comunicacoes ja feitas a bolsa e ao regulador?
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
