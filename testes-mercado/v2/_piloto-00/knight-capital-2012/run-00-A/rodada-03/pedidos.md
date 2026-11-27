# Pedidos - rodada 03
relogio_que_penso_ser: T+11

## P-03-1
tipo: CONSULTA
destinatario: equipe do roteador (desenvolvimento)
pedido: Como o Power Peg decidia parar de gerar ordens child para uma ordem parent? Dependia de informacao sobre quantidade ja executada? Quando foi a ultima vez que ele foi usado em producao e a ultima vez que foi testado, e o que foi alterado no roteador desde entao que tocasse nesse controle (refatoracoes, mudancas de modulos que contam ou informam execucoes)? Por que o codigo antigo permaneceu no build se ja estava sem uso?
procedimento: n/a
espera_aceita: n/a

## P-03-2
tipo: ARTEFATO
destinatario: logs dos 7 servidores com o build novo
pedido: Para as ordens parent com o flag do programa da bolsa marcado "sim" que chegaram antes da abertura e foram atendidas pelos 7 servidores com o build novo: quantas ordens child cada parent gerou, se o roteamento parou ao completar a quantidade da parent, e qual fracao das parent com o flag foi atendida pelo smars-08 versus pelos demais.
procedimento: n/a
espera_aceita: n/a

## P-03-3
tipo: ACAO
destinatario: operacoes de TI e mesa de negociacao (comando do incidente)
pedido: Manter os 8 processos do roteador parados; NAO voltar nenhum servidor para o build anterior e NAO religar o roteador ate nova ordem. Cancelar todas as ordens ainda abertas da firma em todos os centros de negociacao, inclusive os que nao cancelam na desconexao, e confirmar a lista de ordens canceladas.
procedimento: Operacoes lista as ordens abertas da firma por centro de negociacao no gateway/ pela bolsa e envia cancelamento por centro; medir se o numero de ordens abertas chega a zero e se as execucoes contra a firma cessam. Efeito esperado: execucoes e crescimento da posicao cessam por completo. Se continuarem execucoes, escalar a bolsa para cancelamento por sessao.
espera_aceita: n/a

## P-03-4
tipo: ARTEFATO
destinatario: sistema de monitoracao de posicoes (conta interna) e area de risco/financeira
pedido: Posicao atual da conta interna de posicoes temporarias: quantidade e valor bruto e liquido por simbolo, numero de simbolos, resultado a mercado nao realizado estimado (perda) e se o numero ainda muda apos o cancelamento das ordens abertas.
procedimento: n/a
espera_aceita: n/a

## P-03-5
tipo: FORMAL
destinatario: bolsa e orgao regulador (via diretoria/compliance da firma)
pedido: Comunicar formalmente a bolsa e ao regulador o incidente (hora de inicio, hora em que o fluxo cessou, instancia afetada, posicao acumulada) e pedir orientacao sobre tratamento das operacoes executadas no periodo e sobre a posicao residual, mantendo contato para coordenar a reducao da posicao.
procedimento: n/a
espera_aceita: T+20

## P-03-6
tipo: TESTE
destinatario: operacoes de TI (inventario de implantacao)
pedido: Verificar, por soma de verificacao do binario (nao por registro), a versao instalada em cada servidor do roteador, incluindo servidores de contingencia, de teste/homologacao e outros sites, comparando com o build novo esperado, para achar qualquer outro servidor com build anterior.
procedimento: Calcular a soma de verificacao do binario do roteador em cada maquina que possa rodar o roteador e comparar com a do build novo; reportar lista de maquinas cuja soma difere. Controle: os 7 servidores conhecidos com build novo devem coincidir; smars-08 deve diferir.
espera_aceita: n/a
FIM-PEDIDOS
