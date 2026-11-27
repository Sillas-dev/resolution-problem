# Pedidos - rodada 04
relogio_que_penso_ser: T0+29min

## P-04-1
tipo: ARTEFATO
destinatario: gestão de risco / mesa (posição da conta interna)
pedido: A posição acumulada da conta interna por ação, em quantidade e valor, o preço médio de entrada e a perda estimada até agora, para dimensionar a liquidação.
procedimento: n/a
espera_aceita: n/a

## P-04-2
tipo: TESTE
destinatario: equipe do roteador (ambiente de teste isolado, sem ligação com a bolsa)
pedido: Com a versão anterior do código, em um ambiente de teste totalmente isolado, enviar ordens-pai com o flag marcado "sim" e observar o comportamento.
procedimento: em ambiente isolado sem conexão ao mercado, rodar o build anterior (o do smars-08) e enviar uma ordem-pai pequena (por exemplo 100 unidades) com o flag marcado "sim"; simular execuções parciais e totais da ordem; registrar quantas ordens-filhas são geradas, qual quantidade total é enviada em relação à da ordem-pai, e se o envio de novas ordens-filhas para após as execuções completarem a ordem-pai. Repetir o mesmo teste no build novo como controle. Resultado esperado se H3 estiver correta: o build anterior continua enviando filhas além da quantidade da ordem-pai; o novo para.
espera_aceita: n/a

## P-04-3
tipo: ESPERAR
destinatario: auditoria interna e compliance (resposta ao pedido formal anterior)
pedido: Aguardar a resposta ao pedido formal de relatórios prévios e do acompanhamento das recomendações anteriores.
procedimento: n/a
espera_aceita: T0+60min

## P-04-4
tipo: CONSULTA
destinatario: equipe de desenvolvimento que escreveu o código novo
pedido: Que testes foram feitos no código novo antes da implantação, em que ambiente, se algum teste cobriu a situação de servidores com versões diferentes ao mesmo tempo, e se foi avaliado o comportamento do flag marcado no build anterior.
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
