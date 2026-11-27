# Pedidos - rodada 01
relogio_que_penso_ser: T+5 min

## P-01-1
tipo: ACAO
destinatario: operador responsavel pelo roteador automatico de ordens (e quem tiver a chave de parada de emergencia do envio de ordens)
pedido: Interromper imediatamente o envio de novas ordens ao mercado pelo roteador automatico de ordens (parada de emergencia do envio), em todos os servidores do roteador. Nao reiniciar, nao reverter versao e nao apagar nada: preservar logs e estado para investigacao. Informar o que mudou no fluxo de ordens e na conta interna de posicoes temporarias depois da parada, e se alguma ordem ja enviada continua aberta no mercado.
procedimento: Acionar o mecanismo de parada de envio de ordens ao mercado (nao desligar processos nem os servidores), em todas as instancias do roteador; em seguida observar por alguns minutos a taxa de ordens enviadas e o saldo da conta interna de posicoes temporarias; deixar clientes cuja ordem aguarda sem execucao ate decisao posterior.
espera_aceita: n/a

## P-01-2
tipo: CONSULTA
destinatario: a equipe que mantem o roteador automatico de ordens
pedido: Houve alguma mudanca (nova versao, configuracao, instalacao em algum servidor) no roteador ou em sistemas ligados a ele nos ultimos dias, especialmente antes desta abertura? O que foi feito, em quais servidores, por quem e quando?
procedimento: n/a
espera_aceita: n/a

## P-01-3
tipo: ARTEFATO
destinatario: registro de mudancas e implantacoes dos sistemas de negociacao
pedido: Mostre as mudancas e implantacoes dos ultimos dias e a lista de servidores do roteador, com a versao/configuracao instalada em cada um.
procedimento: n/a
espera_aceita: n/a

## P-01-4
tipo: ARTEFATO
destinatario: logs de cada servidor do roteador automatico de ordens
pedido: Mostre os logs de cada servidor do roteador desde antes da abertura: quantas ordens cada servidor enviou por minuto, a que ordens de cliente cada uma corresponde (ou se nao corresponde a nenhuma), e qualquer mensagem de erro, alerta ou comportamento incomum.
procedimento: n/a
espera_aceita: n/a

## P-01-5
tipo: ARTEFATO
destinatario: painel/relatorio da conta interna de posicoes temporarias
pedido: Mostre a evolucao da conta interna de posicoes temporarias desde antes da abertura: tamanho, ritmo de crescimento, ativos mais afetados, limite configurado e se algum alerta ou bloqueio foi disparado.
procedimento: n/a
espera_aceita: n/a

## P-01-6
tipo: CONSULTA
destinatario: area de risco / controles de limites da corretora
pedido: Como o limite dessa conta interna e imposto (bloqueio automatico ou apenas alerta)? Algum controle disparou, foi ignorado ou esta desabilitado? Existe controle de volume maximo de ordens por minuto?
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
