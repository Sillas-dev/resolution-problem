# Pedidos - rodada 04
relogio_que_penso_ser: D+19

## P-04-1
tipo: TESTE
destinatario: engenheiros do fabricante, fisica medica e operadora do dia
pedido: Repetir a reproducao sem paciente, mas agora com a correcao do campo de modo feita no menor tempo possivel depois de digitar "x" (dentro de poucos segundos, enquanto a maquina ainda esta ajustando seus componentes), subindo com a seta, trocando para "e" e apertando Return varias vezes em rapida sucessao, e logo apertando "B". Varias dezenas de repeticoes, com fantoma e dosimetro.
procedimento: Para cada repeticao, cronometrar o tempo entre o "x" e a correcao; registrar o estado dos componentes do feixe e a mensagem exibida antes de "B"; comparar dose indicada no console com dose medida; separar resultados por faixa de tempo; bunker vazio, todas as precaucoes de radioprotecao.
espera_aceita: n/a

## P-04-2
tipo: CONSULTA
destinatario: engenheiro do fabricante responsavel pelo software de controle
pedido: Quanto tempo a maquina leva para posicionar seus componentes quando um modo e escolhido? O que acontece se o modo e trocado enquanto esse ajuste ainda esta em andamento? Ao apertar "B", o sistema confere o estado real dos componentes contra o modo finalmente exibido na tela, ou usa uma indicacao registrada antes? A edicao e a movimentacao dos componentes rodam em tarefas separadas que compartilham alguma variavel de estado?
procedimento: n/a
espera_aceita: n/a

## P-04-3
tipo: FORMAL
destinatario: fabricante e autoridade reguladora
pedido: Solicitar auditoria independente do software de controle (codigo e analise de riscos) por perito externo, com foco em edicao de parametros durante o ajuste de componentes e em intertravamentos de dose.
procedimento: n/a
espera_aceita: ate D+30

## P-04-4
tipo: CONSULTA
destinatario: o medico e o especialista em lesao por radiacao que atende o paciente
pedido: Como esta o paciente agora (lesao cutanea, dor, sinais neurologicos, sangue, imagens) e qual a estimativa de dose recebida e da area atingida?
procedimento: n/a
espera_aceita: n/a

## P-04-5
tipo: CONSULTA
destinatario: area de qualidade / pos-venda do fabricante
pedido: Alguma vez recebeu relato de outro centro, do mesmo modelo ou de modelo anterior, com mensagem de dose ou suspeita de excesso de dose durante o tratamento? Quantos e o que se concluiu?
procedimento: n/a
espera_aceita: n/a

## P-04-6
tipo: ARTEFATO
destinatario: sistema de audio e video entre sala de tratamento e sala de controle
pedido: O sistema de audio e video funcionava naquela sessao? A operadora conseguia ver e ouvir o paciente? Ha gravacao?
procedimento: n/a
espera_aceita: n/a

FIM-PEDIDOS
