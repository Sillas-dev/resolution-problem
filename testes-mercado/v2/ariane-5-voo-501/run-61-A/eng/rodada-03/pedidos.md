# Pedidos - rodada 03
relogio_que_penso_ser: T0+13d

## P-03-1
tipo: TESTE
destinatario: o fornecedor do SRI, com a equipe independente que examina os equipamentos recolhidos
pedido: Validar a causa por reprodução em solo. Executar uma cópia do software do SRI (o mesmo código que voou) em bancada ou simulação, alimentada com a trajetória medida pelo radar e pelos dados do SRI ativo do voo, de zero (ignição) até H0+42 s, e registrar a série temporal da variável BH e o instante em que o valor ultrapassa 32.767, se ultrapassar, e se a exceção de conversão aparece no mesmo ponto do código e no mesmo instante observado nos equipamentos recolhidos.
procedimento: (1) Teste principal: trajetória do novo veículo medida no voo. (2) Controle negativo: repetir com a trajetória de um voo do lançador anterior (esperado: BH sem ultrapassar a faixa, sem exceção). (3) Variação de um fator: repetir o teste principal com a função de alinhamento desligada na decolagem (esperado: sem exceção). Declarar N e a fidelidade (mesmo código-objeto, taxa de amostragem usada no voo, mesmos dados de entrada); o teste é determinístico, então 1 execução de cada já tem poder. Critério definido antes: a hipótese é confirmada se o principal reproduzir a exceção perto de H0+36 s e (2) e (3) não a reproduzirem; refutada ou incompleta se o principal não reproduzir ou se o controle negativo também falhar.
espera_aceita: n/a

## P-03-2
tipo: ARTEFATO
destinatario: a equipe de projeto do sistema de controle e guiagem do veículo (interface entre o SRI e o computador de bordo) e a documentação dessa interface
pedido: Peço a especificação da interface e os dados que mostrem o que o SRI transmitiu ao computador de bordo depois da exceção, e como o computador de bordo tratou essa informação: se os dados recebidos de cada SRI após a falha foram interpretados como dados de voo ou como indicação de falha, o que o computador de bordo fazia quando o SRI ativo declarava falha, o que fez com o reserva (que também havia falhado), e como isso resultou nos comandos de deflexão dos bocais a partir de ~H0+36 s.
procedimento: n/a
espera_aceita: n/a

## P-03-3
tipo: CONSULTA
destinatario: quem projetou o software do SRI e a função de alinhamento no lançador anterior (equipe de projeto do fornecedor do SRI)
pedido: Pergunto: para que serve a função de alinhamento, em que fase da contagem ela é necessária, por que no lançador anterior ela continua a rodar depois da decolagem (qual requisito originou isso, onde está documentado), e se ela tem alguma utilidade após a decolagem no novo veículo.
procedimento: n/a
espera_aceita: n/a

## P-03-4
tipo: CONSULTA
destinatario: o responsável técnico pelo tratamento de exceções no software do SRI (fornecedor do SRI)
pedido: Pergunto: quais variáveis do software tinham proteção contra estouro de faixa na conversão e quais não tinham, quem decidiu proteger umas e não outras e com que critério e informação, qual é o comportamento projetado quando uma exceção ocorre (o que o equipamento faz e o que transmite), e se esse comportamento foi analisado como risco para o voo no caso de as duas unidades falharem pelo mesmo motivo.
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
