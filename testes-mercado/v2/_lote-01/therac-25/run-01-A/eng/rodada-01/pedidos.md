# Pedidos - rodada 01
relogio_que_penso_ser: D+1

## P-01-1
tipo: ACAO
destinatario: eu mesmo (fisico medico) e a chefia do servico de radioterapia
pedido: Retirar a maquina de uso clinico agora (bloqueio e etiqueta de "fora de uso"), remarcar ou desviar os pacientes agendados para segunda-feira para outra unidade/maquina, e NAO reiniciar, reconfigurar, nem permitir manutencao ou limpeza de registros ate que os registros e o estado atual do equipamento sejam copiados e as telas fotografadas.
procedimento: Colocar a etiqueta/bloqueio na maquina, avisar a equipe de operadores e a agenda, copiar os registros do equipamento e fotografar o estado do console sem alterar nada. Efeito esperado: nenhum paciente exposto ate a duvida ser resolvida e evidencias preservadas. Se o efeito for contrario (por exemplo, o log se perder ao desligar ou a copia alterar o estado), paro a copia, mantenho a maquina como esta e peco apoio de quem mantem o sistema.
espera_aceita: n/a

## P-01-2
tipo: ARTEFATO
destinatario: o registro (log) do equipamento e o registro de tratamento do paciente
pedido: Quais mensagens, codigos, parametros de tratamento (modo, energia, dose, unidades de dose entregues), contadores e horarios (com marcacao de tempo) o log da maquina registrou na sessao do paciente, incluindo as duas interrupcoes? Como a 9a sessao difere das 8 anteriores do mesmo paciente nesses registros (prescricao, dose entregue por sessao)?
procedimento: n/a
espera_aceita: n/a

## P-01-3
tipo: CONSULTA
destinatario: a operadora que estava no console durante a sessao
pedido: Descreva passo a passo o que voce fez no console antes de iniciar o feixe nessa sessao (o que digitou ou corrigiu, em que ordem, se houve alguma edicao de parametros ou de modo), o que apareceu na tela a cada interrupcao, o que voce fez depois da primeira interrupcao e como percebeu que o paciente chamou (som, video, outro meio) e se o canal de comunicacao com a sala estava funcionando.
procedimento: n/a
espera_aceita: n/a

## P-01-4
tipo: ARTEFATO
destinatario: o registro de manutencao/servico e de mudancas da maquina (engenharia de manutencao)
pedido: Quais intervencoes de manutencao, trocas de componente, atualizacoes ou alteracoes de software/configuracao, chamados tecnicos e falhas ou mensagens de erro anteriores a maquina teve nos ultimos meses, com as datas?
procedimento: n/a
espera_aceita: n/a

## P-01-5
tipo: FORMAL
destinatario: o fabricante da maquina e a autoridade reguladora de equipamentos medicos
pedido: Notificar formalmente o evento (duas interrupcoes com mensagem de malfuncionamento, dose indicada muito abaixo da prescrita, queixa de queimacao/choque pelo paciente) e solicitar: se ha relatos conhecidos de eventos similares com este modelo e versao de software, avisos de seguranca em vigor, e o significado tecnico da mensagem de malfuncionamento com o numero que apareceu.
procedimento: n/a
espera_aceita: ate D+4

## P-01-6
tipo: CONSULTA
destinatario: o medico que examinou o paciente
pedido: Reavalie o paciente ainda hoje (contato imediato com ele): onde exatamente e a dor e como e (queimacao, choque, formigamento, fraqueza ou perda de sensibilidade), ha qualquer alteracao na pele ou nos tecidos da regiao tratada e em outras areas, e como evoluiu desde ontem. Qual a posicao do paciente e o campo tratado em relacao ao local da dor?
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
