# Pedidos - rodada 04
relogio_que_penso_ser: T0+6,5d

## P-04-1
tipo: TESTE
destinatario: o laboratório de ensaios do SRI (bancada com o equipamento SRI real ou unidade de qualificação idêntica, com o mesmo software de voo)
pedido: Reproduzir a falha em solo (controle positivo): alimentar o SRI com os dados de movimento que o novo lançador realmente teve nos primeiros 40 segundos (reconstruídos da telemetria e do radar), com o modo de voo iniciando em H0-3 s e a função de alinhamento rodando como no voo, e verificar se ele deixa de enviar dados válidos por volta de H0+36,7 s e se o padrão de diagnóstico enviado no barramento é igual ao registrado no voo.
procedimento: Bancada com unidade SRI real (ou idêntica) e o software exatamente como voou; entrada reproduzindo, em tempo real e com a mesma taxa de atualização, o movimento reconstruído do voo; gravar a saída no barramento e o estado interno desde H0-3 s até H0+45 s. Repetir 3 vezes. Critério definido antes: sucesso da reprodução = em pelo menos 2 de 3 execuções a unidade deixa de enviar dados válidos entre H0+36 s e H0+37,5 s e o padrão de diagnóstico coincide com o do voo; falha = nenhuma das 3 falha nesse intervalo (poder: detecta taxas de falha acima de cerca de 60% com 3 execuções). Sem pessoas expostas; equipamento de bancada.
espera_aceita: n/a

## P-04-2
tipo: TESTE
destinatario: o laboratório de ensaios do SRI (mesma bancada do P-04-1)
pedido: Controle negativo: com a mesma bancada, o mesmo software e a mesma configuração do P-04-1, alimentar o SRI com os dados de movimento de um voo típico do lançador anterior nos primeiros 40 segundos e verificar se o SRI continua enviando dados válidos além de H0+45 s.
procedimento: Mesma montagem do P-04-1, mudando só a entrada de movimento (um fator): trajetória típica do lançador anterior, tempo real, mesma taxa; 3 execuções; gravar saída no barramento e estado interno até H0+50 s. Critério definido antes: controle negativo válido = nas 3 execuções o SRI permanece válido até H0+50 s; se falhar em alguma, a causa não está só no perfil do novo lançador e o P-04-1 perde poder de discriminar.
espera_aceita: n/a

## P-04-3
tipo: CONSULTA
destinatario: a equipe do software do SRI
pedido: Para as operações numéricas da função de alinhamento: quais tinham proteção contra valor fora da faixa e quais não tinham, e qual foi a justificativa registrada para não proteger as que não tinham?
procedimento: n/a
espera_aceita: n/a

## P-04-4
tipo: CONSULTA
destinatario: a coordenação do projeto do sistema de controle de voo (responsável pela interface entre trajetória e SRI)
pedido: Os requisitos e valores da trajetória do novo lançador foram entregues à equipe do SRI e comparados com as faixas de valores que o SRI aceita? Quem era o responsável por essa verificação e ela está registrada?
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
