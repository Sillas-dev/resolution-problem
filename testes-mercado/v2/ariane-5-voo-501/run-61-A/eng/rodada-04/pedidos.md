# Pedidos - rodada 04
relogio_que_penso_ser: T0+21d

## P-04-1
tipo: TESTE
destinatario: a equipe de ensaios de bancada do computador de bordo (software de voo), com o fornecedor do SRI, sob supervisão da comissão
pedido: Peço um ensaio de bancada, com o código real do computador de bordo, que reproduza o que o SRI enviou nos instantes da falha: o SRI ativo declarando falha e parando de enviar dados de voo válidos, seguido ~0,05 s depois do reserva, e registrar o que o computador de bordo fez: qual atitude/velocidade usou, que comandos de deflexão gerou para os bocais e se esses comandos coincidem com a deflexão extrema medida em voo a partir de ~H0+36 s.
procedimento: (1) Teste principal: injetar na entrada do computador de bordo a indicação de falha e os dados que o SRI transmitiu (conteúdo do barramento reconstruído dos equipamentos recolhidos e da telemetria), com a trajetória do voo; registrar saídas de comando de bocais ao longo do tempo. (2) Controle negativo: mesma bancada com os dois SRI enviando dados válidos (esperado: comandos nominais). (3) Variação de um fator: só o SRI ativo com falha e o reserva válido (esperado: comandos nominais com troca para o reserva). Declarar N e fidelidade (código real, mesmo ritmo de barramento); teste determinístico, 1 execução de cada. Critério antes: a cadeia exceção→comando é confirmada se (1) reproduz a deflexão extrema e (2) e (3) não; refutada ou incompleta se (1) gerar comandos nominais.
espera_aceita: n/a

## P-04-2
tipo: ARTEFATO
destinatario: a equipe de telemetria
pedido: Nos dados recebidos em solo entre H0+35 s e H0+42 s, peço o que o computador de bordo informou ter recebido de cada SRI (valores de atitude e velocidade, indicadores de falha ou validade) e o instante em que cada indicador mudou; e, se o campo existe, a atitude que o computador de bordo usava para comandar os bocais naquele intervalo.
procedimento: n/a
espera_aceita: n/a

## P-04-3
tipo: FORMAL
destinatario: o responsável pela garantia do produto e pela segurança de voo do programa, por solicitação formal da comissão
pedido: Solicitação formal da comissão: (a) a análise de modos de falha e de segurança do SRI, do computador de bordo e da interface entre eles, e se previa a falha simultânea das duas unidades pelo mesmo motivo; (b) quem revisou essa análise e se houve revisão independente do projeto do software; (c) quem aceitou formalmente, e com que informação, que o SRI e o software herdados dispensassem verificação contra a trajetória do novo veículo; (d) qualquer alerta, ressalva ou ação aberta registrada sobre isso.
procedimento: n/a
espera_aceita: T0+30d

## P-04-4
tipo: CONSULTA
destinatario: o responsável pelo projeto de trajetória do novo veículo
pedido: Pergunto: quanto a velocidade horizontal do novo veículo nos primeiros ~40 s de voo é maior que a do lançador anterior, quando essa diferença foi conhecida e se alguém a comunicou ao fornecedor do SRI ou à equipe que mantém o software do SRI; e se o novo veículo mantém a janela de retenção de contagem entre cerca de H0-9 s e H0-5 s que justificava o alinhamento prolongado.
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
