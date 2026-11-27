# Pedidos - rodada 01
relogio_que_penso_ser: T+3

## P-01-1
tipo: ARTEFATO
destinatario: painel de monitoramento do roteador automatico de ordens
pedido: Taxa de ordens enviadas ao mercado por minuto desde o inicio do pregao, comparada com a taxa de pedidos de clientes recebidos no mesmo periodo.
procedimento: n/a
espera_aceita: n/a

## P-01-2
tipo: CONSULTA
destinatario: equipe que mantem o sistema roteador de ordens
pedido: Houve alguma implantacao, mudanca de configuracao ou de software no roteador (ou em sistemas ligados a ele) nos ultimos dias, especialmente nas horas antes da abertura? O que exatamente, quando e em quais servidores?
procedimento: n/a
espera_aceita: n/a

## P-01-3
tipo: ARTEFATO
destinatario: log de ordens enviadas pelo roteador ao mercado
pedido: Amostra das ordens enviadas nos primeiros minutos do pregao: simbolos, quantidades, identificadores, estado de confirmacao/execucao de cada uma, e se ha repeticao de ordens identicas ou ligadas a mesma ordem de origem.
procedimento: n/a
espera_aceita: n/a

## P-01-4
tipo: ARTEFATO
destinatario: sistema de posicoes da conta interna de posicoes temporarias
pedido: Composicao atual da conta (por simbolo, lado e quantidade), horario em que comecou a crescer e ritmo de crescimento, e qual e o limite configurado.
procedimento: n/a
espera_aceita: n/a

## P-01-5
tipo: ACAO
destinatario: operacoes / responsavel pelo roteador automatico de ordens
pedido: Pausar imediatamente o envio de NOVAS ordens do roteador ao mercado (chave de parada/bloqueio de saida), sem reiniciar nem apagar processos, estado ou logs, mantendo a coleta de evidencia. Informar o que acontece com o fluxo e com a conta interna apos a pausa.
procedimento: Acionar o bloqueio de saida do roteador (nao o desligamento/reinicio dos processos); observar a taxa de ordens enviadas e o crescimento da conta interna nos minutos seguintes.
espera_aceita: n/a

## P-01-6
tipo: ARTEFATO
destinatario: inventario/implantacao dos servidores que executam o roteador
pedido: Para cada servidor que executa o roteador: versao do software e da configuracao implantadas, data da ultima implantacao, e quais deles estao enviando ordens em excesso.
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
