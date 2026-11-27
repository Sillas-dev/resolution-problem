# Pedidos - rodada 01
relogio_que_penso_ser: T+3

## P-01-1
tipo: ACAO
destinatario: equipe de operacoes de TI com autoridade sobre o roteador automatico de ordens (e o comando do incidente)
pedido: Primeiro, copiar para local seguro os logs e o estado atual (ordens enviadas, ordens abertas, posicoes, configuracao em memoria) do roteador automatico de ordens em todas as instancias; em seguida suspender o envio de NOVAS ordens do roteador automatico ao mercado (interruptor de emergencia no roteador, em todas as instancias) e cancelar as ordens dele ainda abertas no mercado. Nao liquidar posicoes nem reiniciar servidores agora. Pedir a bolsa que acompanhe e confirme se o fluxo de ordens da firma cessou.
procedimento: Executar a copia (minutos, sem parar nada), depois acionar a suspensao em todas as instancias simultaneamente. Medir a taxa de ordens enviadas por minuto vindas da firma (painel da bolsa ou do gateway) nos 2 minutos seguintes e o tamanho da conta interna de posicoes temporarias. Efeito esperado: taxa cai a ~zero e a conta interna para de crescer. Se a taxa nao cair, ha outro emissor ou a suspensao nao pegou em alguma instancia: nesse caso bloquear a sessao de envio da firma no ponto de acesso a bolsa e reportar. Reversao: religar o envio (criterio de retirada: causa entendida e correcao validada em ambiente controlado).
espera_aceita: n/a

## P-01-2
tipo: CONSULTA
destinatario: equipe que implanta e mantem o roteador automatico de ordens (e demais sistemas ligados a ele)
pedido: O que foi alterado ou implantado, de qualquer tipo (codigo, configuracao, parametros, dados de referencia, infraestrutura), no roteador automatico e nos sistemas que alimentam ou recebem dele, nos ultimos dias e especialmente na ultima noite/antes da abertura do pregao? Quais servidores/instancias receberam cada mudanca e quais nao?
procedimento: n/a
espera_aceita: n/a

## P-01-3
tipo: ARTEFATO
destinatario: logs/painel de monitoracao do roteador automatico e do gateway de saida de ordens
pedido: Serie por minuto desde a abertura (e do pre-abertura, se houver) de: ordens recebidas por origem (pedidos de clientes versus fluxo interno), ordens enviadas ao mercado, execucoes/confirmacoes recebidas e latencia das confirmacoes; e, para uma amostra de ordens de clientes, quantas ordens enviadas ao mercado cada uma gerou e qual o estado dela no sistema. Incluir a distribuicao por instancia/servidor e por simbolo.
procedimento: n/a
espera_aceita: n/a

## P-01-4
tipo: ARTEFATO
destinatario: inventario de implantacao/gerenciamento de configuracao dos servidores do roteador automatico
pedido: Para cada servidor/instancia do roteador automatico: versao do software instalada, data/hora da ultima implantacao, e diferencas de configuracao ou de parametros entre os servidores.
procedimento: n/a
espera_aceita: n/a

## P-01-5
tipo: CONSULTA
destinatario: equipe de gestao de risco e controles de pre-negociacao
pedido: Que limites e controles existem antes do envio de ordens ao mercado (posicao maxima da conta interna de posicoes temporarias, taxa de ordens, valor total, bloqueio automatico) e eles bloqueiam ou apenas alertam? Quando o limite da conta interna foi ultrapassado e quando e a quem o alerta chegou? Ha interruptor de emergencia e quem o aciona?
procedimento: n/a
espera_aceita: n/a

## P-01-6
tipo: CONSULTA
destinatario: pessoa de monitoracao/mesa de operacoes que viu primeiro o problema
pedido: Qual foi a hora exata do primeiro sinal anormal, qual foi esse sinal (primeiros simbolos, tipo de ordem, lado, antes ou depois da abertura) e o que foi visto nos minutos imediatamente anteriores (ordens de teste, lotes, mensagens de erro, alarmes)?
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
