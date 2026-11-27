# Pedidos - rodada 03
relogio_que_penso_ser: T0+15min

## P-03-1
tipo: TESTE
destinatario: operador de producao / equipe que mantem os 8 servidores do roteador
pedido: Comparar a versao do software instalada nos 8 servidores parados.
procedimento: Em cada um dos 8 servidores, sem iniciar o processo, ler a versao do software do roteador e calcular a assinatura (checksum) dos arquivos executaveis e de configuracao instalados; depois comparar os 8 resultados entre si e com o pacote da ultima implantacao. Resultado esperado: se todos forem identicos entre si e iguais ao pacote, H1 (instalacao desigual) cai; se algum servidor divergir, H1 sobe e identifico qual. Nada e alterado, reiniciado nem apagado.
espera_aceita: n/a

## P-03-2
tipo: ARTEFATO
destinatario: registro de mensagens enviadas ao mercado guardado em cada um dos 8 servidores
pedido: Quantas ordens cada um dos 8 servidores enviou ao mercado desde a abertura de hoje ate a parada.
procedimento: n/a
espera_aceita: n/a

## P-03-3
tipo: ARTEFATO
destinatario: registro de alteracoes de codigo da ultima versao implantada do sistema de roteamento
pedido: O que mudou no codigo na ultima versao implantada em relacao a anterior, incluindo qualquer rotina antiga, de teste ou desativada que tenha sido tocada ou reaproveitada.
procedimento: n/a
espera_aceita: n/a

## P-03-4
tipo: CONSULTA
destinatario: risco
pedido: O limite da conta interna de posicoes temporarias: o que acontece quando ele e ultrapassado (bloqueio automatico das ordens, alerta a alguem, ou nada)?
procedimento: n/a
espera_aceita: n/a

## P-03-5
tipo: CONSULTA
destinatario: operador de producao responsavel pelo roteador
pedido: Nos minutos e horas antes da abertura de hoje, algum sistema de roteamento emitiu aviso, erro ou mensagem automatica fora do normal, e alguem viu ou respondeu?
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
