# Pedidos - rodada 05
relogio_que_penso_ser: D+30

## P-05-1
tipo: TESTE
destinatario: engenheiros do fabricante e fisica medica
pedido: Numa repeticao em que a falha ocorre (sem paciente, sem emitir feixe se possivel), registrar o estado real dos componentes do feixe e da corrente/intensidade internas e compara-lo com o modo e a energia mostrados na tela antes do "beam ready".
procedimento: Reproduzir a entrada rapida com leitura de estado interno do controle e posicao dos componentes por diagnostico do fabricante; registrar valores de tela vs. valores internos e a causa da divergencia.
espera_aceita: n/a

## P-05-2
tipo: TESTE
destinatario: engenheiros do fabricante, fisica medica e operadora
pedido: Verificar se uma contramedida operacional elimina a falha: depois de corrigir o campo de modo com a seta, nao usar Return em sequencia mas aguardar o ajuste terminar (ou reiniciar a entrada da prescricao do zero), antes de apertar "B". Repetir o mesmo numero de vezes que as repeticoes rapidas que falharam, com dosimetro e fantoma.
procedimento: Comparar taxa de falha com e sem a contramedida, com dose indicada vs medida em cada tentativa; bunker vazio.
espera_aceita: n/a

## P-05-3
tipo: ACAO
destinatario: autoridade reguladora e centros que usam este modelo de maquina (por meio do regulador e do fabricante)
pedido: Emitir um alerta urgente: correcao de campo de modo por edicao rapida pode causar sobredose grave com a tela normal; suspender a pratica de corrigir parametros por edicao e exigir entrada completa do zero e conferencia independente de dose, ate correcao do fabricante.
procedimento: Enviar comunicado escrito do servico, cobrar do fabricante um aviso de seguranca ao campo e registrar a confirmacao de recebimento por cada centro.
espera_aceita: n/a

## P-05-4
tipo: CONSULTA
destinatario: medicos, operadores e fisicos do servico
pedido: Ha outros pacientes tratados nesta maquina com sintomas inexplicados (queimacao, neuropatia, nausea, lesao fora do campo) ou com mensagens MALFUNCTION em ocasioes anteriores, mesmo que tenham sido repetidas e concluidas?
procedimento: n/a
espera_aceita: n/a

## P-05-5
tipo: CONSULTA
destinatario: engenheiro do fabricante
pedido: Esta versao de software e/ou esta maquina eliminou intertravamentos de hardware que existiam em modelos anteriores, passando a depender so do software para evitar uma configuracao de feixe incompativel com o modo selecionado? Por que o monitor de dose satura em vez de interromper o feixe?
procedimento: n/a
espera_aceita: n/a

## P-05-6
tipo: CONSULTA
destinatario: chefia do servico e operadora
pedido: Qual o procedimento do servico quando aparece MALFUNCTION com TREATMENT PAUSE? A operadora retomou o tratamento sem checagem independente nas duas ocasioes? Quem a orientou a retomar e que registro foi feito?
procedimento: n/a
espera_aceita: n/a

FIM-PEDIDOS
