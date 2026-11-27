# Pedidos - rodada 03
relogio_que_penso_ser: D+5

## P-03-1
tipo: TESTE
destinatario: engenheiros do fabricante com a equipe de fisica medica e a operadora do dia
pedido: Reproduzir a sequencia exata da operadora, sem paciente: digitar "x" no campo de modo, subir com a seta ate o campo de modo, trocar para "e", apertar Return varias vezes ate voltar a linha de comando, e apertar "B", com um fantoma no isocentro e dosimetro medindo a dose realmente entregue, comparada com a indicada no console. Repetir variando a velocidade de digitacao, de lenta ate a rapida de operadora experiente, e variando o tempo entre digitar o "x" e concluir a correcao.
procedimento: Medicao com dosimetro calibrado no fantoma por tentativa; registrar velocidade de digitacao, tempo da correcao, mensagem exibida, dose indicada no console versus dose medida; bunker vazio, operacao da sala de controle, com todas as precaucoes de radioprotecao; maquina so volta a servico clinico depois.
espera_aceita: n/a

## P-03-2
tipo: CONSULTA
destinatario: a chefia do servico e os demais operadores da maquina
pedido: Como os operadores corrigem normalmente um campo digitado errado: voltam com a seta e reescrevem rapidamente? Qual a velocidade tipica de digitacao e correcao? Ja viram o sistema se comportar de modo estranho, mensagens sem explicacao ou doses diferentes do esperado em alguma outra ocasiao?
procedimento: n/a
espera_aceita: n/a

## P-03-3
tipo: CONSULTA
destinatario: engenheiro do fabricante
pedido: O que mede "dose input 2"? Quantos canais de medida de dose existem e o que o codigo 54 compara? De onde vem a dose indicada no console e em que condicao ela pode ficar muito abaixo da dose realmente entregue sem que o sistema acuse?
procedimento: n/a
espera_aceita: n/a

## P-03-4
tipo: CONSULTA
destinatario: engenheiro do fabricante
pedido: Como foi feito o teste de um dia no hospital (que sequencia e em que velocidade foi digitada)? Esse software veio de versao anterior da maquina, e protecoes (intertravamentos de hardware) foram retiradas ou substituidas por software nessa versao?
procedimento: n/a
espera_aceita: n/a

## P-03-5
tipo: ACAO
destinatario: o medico do paciente e a direcao do servico
pedido: Comunicar o paciente com franqueza e encaminha-lo hoje a um especialista em lesao por radiacao para avaliacao da area das costas, exames de sangue e acompanhamento da evolucao, e nao dar continuidade ao tratamento dele nesta maquina.
procedimento: Telefonar ao paciente, marcar consulta urgente, registrar o evento no prontuario e acompanhar diariamente.
espera_aceita: n/a

## P-03-6
tipo: FORMAL
destinatario: autoridade reguladora de saude/radiologia e outros centros que usam o mesmo modelo de maquina
pedido: Notificar o evento e perguntar se ha registro de incidentes parecidos com a mesma mensagem ou com excesso de dose em outros centros que usam o mesmo modelo.
procedimento: n/a
espera_aceita: ate D+8

FIM-PEDIDOS
