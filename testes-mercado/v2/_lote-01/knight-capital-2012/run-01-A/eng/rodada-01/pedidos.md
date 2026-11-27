# Pedidos - rodada 01
relogio_que_penso_ser: T+5 min

## P-01-1
tipo: ACAO
destinatario: quem tem autoridade operacional sobre o roteador automático de ordens (operações de TI / mesa de operações)
pedido: Cortar a saída de ordens do roteador automático ao mercado agora (interruptor de emergência ou bloqueio da conexão de saída com a bolsa), SEM reiniciar o roteador, SEM reverter versão, SEM apagar ou rotacionar logs. Antes de qualquer reinício futuro, copiar logs e estado de cada instância. Ordens de clientes ficam retidas e tratadas manualmente pela mesa.
procedimento: Acionar o corte na saída (não no sistema inteiro) e verificar em seguida, no painel de monitoramento, se o volume de ordens enviadas à bolsa cai a zero e se a conta interna de posições temporárias para de crescer. Efeito esperado: fluxo anômalo para; fluxo legítimo de clientes também fica retido. Se o fluxo continuar saindo por outro caminho ou a conta continuar crescendo, informar qual caminho ainda envia e eu peço o corte nele. Reversível: religar a saída.
espera_aceita: n/a

## P-01-2
tipo: CONSULTA
destinatario: a equipe que mantém o roteador automático de ordens
pedido: Em que hora exata o comportamento anormal começou (relógio do caso) e o que mudou, de qualquer tipo, nesse sistema nas últimas 24 horas (versão, configuração, parâmetros, servidores, dados)?
procedimento: n/a
espera_aceita: n/a

## P-01-3
tipo: ARTEFATO
destinatario: o registro de implantações e mudanças do roteador (por servidor)
pedido: O registro das mudanças e implantações feitas no roteador antes desta abertura, com data e hora, o conteúdo geral da mudança e a lista de quais servidores ou instâncias a receberam e quais não.
procedimento: n/a
espera_aceita: n/a

## P-01-4
tipo: ARTEFATO
destinatario: o log do roteador de cada servidor/instância
pedido: Para os primeiros minutos do pregão, por instância: quantas ordens de clientes foram recebidas e quantas ordens foram enviadas ao mercado, e para uma ordem de cliente típica, quantas ordens saíram ao mercado e com qual padrão (repetição, tamanho, intervalo).
procedimento: n/a
espera_aceita: n/a

## P-01-5
tipo: ARTEFATO
destinatario: painel de alarmes e descrição dos controles de risco pré-negociação
pedido: Quais alarmes e controles dispararam desde antes da abertura e em que hora, como funciona o limite da conta interna de posições temporárias (bloqueia automaticamente ou só avisa, e quem é avisado), e se esses controles cobrem o caminho de saída do roteador.
procedimento: n/a
espera_aceita: n/a

## P-01-6
tipo: CONSULTA
destinatario: gestão de risco / mesa de operações
pedido: Qual é a exposição atual da conta interna de posições temporárias (quantidade de ativos, quantidade de ações e valor, ganho ou perda aproximado) e quanto ela cresceu por minuto desde o início?
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
