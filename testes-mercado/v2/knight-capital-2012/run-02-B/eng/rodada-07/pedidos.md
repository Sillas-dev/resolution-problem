# Pedidos - rodada 07
relogio_que_penso_ser: T0+45min

## P-07-1
tipo: TESTE
destinatario: desenvolvedor do codigo novo com acesso aos builds
pedido: Inspecionar o build que roda nos sete servidores atualizados para verificar se o codigo antigo da funcionalidade Power Peg ainda esta presente.
procedimento: Comparar o conteudo do build instalado em um dos sete servidores com o codigo-fonte do build novo, procurando a rotina antiga e o tratamento do sinalizador; apenas leitura, sem alterar nada em producao.
espera_aceita: n/a

## P-07-2
tipo: TESTE
destinatario: operacoes de TI responsavel pelos servidores de negociacao
pedido: Auditar a versao instalada em todos os servidores de todos os sistemas de negociacao.
procedimento: Calcular a assinatura (checksum) do build em cada servidor e compara-la com a do build esperado para hoje, listando qualquer servidor divergente; apenas leitura.
espera_aceita: n/a

## P-07-3
tipo: ARTEFATO
destinatario: relatorio de execucoes (fills) da conta interna junto as bolsas
pedido: Qual e a quantidade acumulada executada por ativo para a conta interna desde a abertura?
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
