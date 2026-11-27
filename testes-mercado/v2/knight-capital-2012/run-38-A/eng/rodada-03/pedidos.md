# Pedidos - rodada 03
relogio_que_penso_ser: T0+21min

## P-03-1
tipo: ARTEFATO
destinatario: a bolsa (vigilância de mercado / registro de ordens recebidas da firma)
pedido: A quantidade de ordens recebidas da firma por minuto desde a abertura, mostrando o minuto de T0+10 a T0+20min, para confirmar se a taxa caiu após o isolamento do servidor smars-08 em T0+13min e quantas ordens ainda estão abertas.
procedimento: n/a
espera_aceita: n/a

## P-03-2
tipo: ARTEFATO
destinatario: equipe do roteador (histórico de versionamento do código)
pedido: O histórico de alterações da lógica antiga que o flag acionava no build anterior: data da última alteração, e se alguma alteração mudou a forma como ela registra a quantidade já preenchida e quando ela deixa de enviar novas ordens-filhas. Se o histórico não existir, o código dessa parte na versão anterior com a leitura de quem a mantém.
procedimento: n/a
espera_aceita: n/a

## P-03-3
tipo: ARTEFATO
destinatario: operação de TI e monitoramento do roteador
pedido: Os alertas, mensagens automáticas e registros de erro gerados pelo roteador e pelo monitoramento antes e durante a abertura de hoje: quais foram, para quem foram enviados, quando, e o que foi feito a respeito.
procedimento: n/a
espera_aceita: n/a

## P-03-4
tipo: FORMAL
destinatario: auditoria interna e compliance
pedido: Solicitação formal dos relatórios e avisos prévios sobre implantação de software, controle de versões e controles de limite de posição, e do acompanhamento das recomendações anteriores (o que foi pedido, o que foi feito, o que ficou aberto). Antes de formalizar, já pedimos informalmente à gestão de risco e à gestão de tecnologia e não houve dado.
procedimento: n/a
espera_aceita: T0+60min
FIM-PEDIDOS
