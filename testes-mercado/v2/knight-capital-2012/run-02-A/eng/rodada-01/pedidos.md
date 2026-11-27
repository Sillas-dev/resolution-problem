# Pedidos - rodada 01
relogio_que_penso_ser: T0+5min

## P-01-1
tipo: ACAO
destinatario: responsavel pela operacao de negociacao/risco com autoridade para bloquear o envio de ordens do roteador automatico
pedido: Interromper agora a SAIDA de novas ordens geradas automaticamente pelo roteador para o mercado (cortar o envio, sem desligar o registro dos pedidos de clientes que chegam e sem apagar logs nem estado), registrando a hora exata do corte. Antes ou em paralelo, copiar os logs e o estado atual do roteador para guarda. Informar qual foi o corte aplicado (menor corte possivel que cessa o fluxo) e se o fluxo de ordens na bolsa e o crescimento da conta interna cessaram.
procedimento: Acionar o bloqueio de saida do roteador automatico (ou o interruptor de emergencia equivalente) e observar, nos minutos seguintes, o numero de ordens enviadas por minuto e o saldo da conta interna de posicoes temporarias. Efeito esperado: ordens por minuto caem a ~zero e a conta para de crescer. Se ao contrario o fluxo continuar (origem diferente do roteador ou outra instancia), escalo para desconectar as sessoes com o mercado pelas instancias remanescentes e pedir a bolsa que bloqueie as ordens dessa origem. Risco conhecido: ordens ja vivas na bolsa e a posicao aberta continuam expostas; a decisao de cancelar ordens vivas e de zerar posicao fica com mesa/risco, em um proximo pedido. Criterio de retirada: causa identificada e corrigida, teste restrito com razao ordens/pedidos de clientes normal, liberacao por quem decide.
espera_aceita: n/a

## P-01-2
tipo: ARTEFATO
destinatario: equipe que mantem o sistema de roteamento (registro de mudancas e implantacoes)
pedido: O registro de mudancas, implantacoes e alteracoes de configuracao do sistema de roteamento e dos sistemas ligados a ele, dos ultimos dias ate agora, indicando para cada mudanca a data/hora, o que mudou e em quais instancias/servidores foi aplicada, e se todas as instancias estao hoje com a mesma versao e configuracao.
procedimento: n/a
espera_aceita: n/a

## P-01-3
tipo: ARTEFATO
destinatario: log do roteador automatico de ordens (e registro de pedidos de clientes recebidos)
pedido: Para a janela desde a abertura do pregao ate agora: o numero de pedidos de clientes recebidos e o numero de ordens enviadas ao mercado, e uma amostra das ordens enviadas mostrando, para um mesmo pedido de cliente, quantas ordens foram geradas, se ha repeticao de identificadores e qual a origem marcada de cada ordem (cliente ou geracao interna).
procedimento: n/a
espera_aceita: n/a

## P-01-4
tipo: ARTEFATO
destinatario: sistema de posicoes/risco que controla a conta interna de posicoes temporarias
pedido: O historico da conta interna de posicoes temporarias desde o dia anterior ate agora: horario exato em que passou a crescer de forma anormal, qual era o limite e como ele e aplicado (alerta ou bloqueio), e que tipos/origens de ordens a alimentam.
procedimento: n/a
espera_aceita: n/a

## P-01-5
tipo: CONSULTA
destinatario: contato da bolsa que ligou (supervisao de mercado)
pedido: O que a bolsa observa do seu lado: a partir de que horario exato comecou o fluxo anormal, de quais sessoes/identificadores de conexao nossas ele vem e se a bolsa ve algo diferente entre elas, e se outros participantes relataram problemas parecidos.
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
