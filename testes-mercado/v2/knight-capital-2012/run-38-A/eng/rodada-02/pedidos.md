# Pedidos - rodada 02
relogio_que_penso_ser: T0+13min

## P-02-1
tipo: ACAO
destinatario: operação de TI do roteador
pedido: Contenção seletiva e reversível: isolar o servidor smars-08, retirando-o do roteamento e cortando as sessões dele com a bolsa e com a conta interna, sem reiniciar e sem alterar nada nos outros sete servidores. Não reverter a versão dos outros sete para a anterior.
procedimento: (1) com o smars-08 isolado (sem reiniciar o processo, mantendo logs e memória), comparar a taxa de ordens enviadas ao mercado por minuto e o crescimento da posição da conta interna nos 3 minutos antes e nos 3 minutos depois do isolamento; efeito esperado: a taxa total cai para o nível proporcional às ordens-pai dos clientes e a posição para de crescer; (2) se a taxa não cair, o fluxo tem outra origem: informar e pedir a bolsa para desconectar todas as sessões da firma e cancelar as ordens abertas; (3) reversão: reconectar o smars-08 somente após critério de retirada (causa corrigida e build igual ao dos outros sete).
espera_aceita: n/a

## P-02-2
tipo: CONSULTA
destinatario: gestão de TI que aprovou e priorizou a implantação do código novo
pedido: Quem decidiu o prazo e a ordem da implantação do código novo entre 27 e 31/jul, com que informação, que revisão independente e teste em ambiente de homologação foram exigidos antes, havia checklist de conferência final em todos os servidores, e houve avisos anteriores de auditoria, compliance ou da equipe sobre esse processo e o que ficou aberto.
procedimento: n/a
espera_aceita: n/a

## P-02-3
tipo: CONSULTA
destinatario: a pessoa ou equipe que executou a instalação do código novo nos servidores entre 27 e 31/jul
pedido: O que foi feito em cada um dos oito servidores (de forma manual ou automatizada), em que dias, como foi conferido que cada um recebeu o código novo, e por que o smars-08 ficou com a versão anterior.
procedimento: n/a
espera_aceita: n/a

## P-02-4
tipo: ARTEFATO
destinatario: equipe de desenvolvimento que mantém o código do roteador
pedido: O código-fonte e o histórico da parte que trata ordens-pai e ordens-filhas, na versão anterior a 27/jul e na nova, incluindo o parâmetro ou opção ativado para hoje para o programa da bolsa: o que a versão anterior faz quando recebe esse parâmetro ativado, se ela conta os preenchimentos antes de enviar mais ordens-filhas, e se há na versão anterior lógica que foi removida ou reaproveitada na nova.
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
