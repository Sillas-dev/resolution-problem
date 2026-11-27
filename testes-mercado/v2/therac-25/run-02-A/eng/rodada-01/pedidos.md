# Pedidos - rodada 01
relogio_que_penso_ser: T0+1d

## P-01-1
tipo: ACAO
destinatario: direcao do servico e coordenacao da operacao do equipamento (eu, como fisico medico, executo a retirada)
pedido: Retirar a maquina do uso clinico e do agendamento de segunda-feira, bloqueando o uso por todos os operadores, sem desligar, reiniciar, limpar mensagens de erro nem entrar em modo de manutencao antes de copiarmos os registros do sistema. Efeito esperado: nenhum outro paciente e exposto enquanto a causa nao e conhecida; efeito colateral: pacientes remanejados ou adiados. Se ocorrer o contrario (ex.: pressao para reativar, ou perda de registros por reinicio automatico), registrarei o aviso, copiarei os registros imediatamente e escalarei a direcao.
procedimento: Comunicar a decisao a direcao e a equipe de operacao; sinalizar fisicamente o equipamento como fora de servico; confirmar com a recepcao/planejamento que ninguem sera agendado; pedir que ninguem acesse o equipamento exceto eu. Criterio de retirada: causa identificada e corrigida, saida e interlocks verificados de forma independente por mim e liberacao pelo responsavel pela seguranca e pelo fabricante, com retorno escalonado.
espera_aceita: n/a

## P-01-2
tipo: ARTEFATO
destinatario: o registro (log) do console e do controlador do equipamento, referente a sessao do evento
pedido: Fornecer a copia integral, com horarios, do registro do sistema na sessao do evento: sequencia de mensagens e codigos exibidos, parametros programados de tratamento, modo de operacao, dose ou unidades indicadas por canal/monitor, ordem e horario de cada interrupcao e de cada acao do operador.
procedimento: n/a
espera_aceita: n/a

## P-01-3
tipo: CONSULTA
destinatario: a operadora que estava no console durante a sessao
pedido: Descrever em ordem, com os horarios que lembra, tudo o que fez e viu desde a preparacao do paciente ate o fim do evento: o que digitou ou editou no console, o que a tela mostrou em cada interrupcao, o que fez depois da primeira interrupcao (retomou, reiniciou, mudou algo), como e quando ouviu o paciente, e se ja tinha visto essa mensagem antes nesta maquina.
procedimento: n/a
espera_aceita: n/a

## P-01-4
tipo: ARTEFATO
destinatario: o registro de manutencao e de mudancas do equipamento (servico tecnico / engenharia clinica)
pedido: Fornecer o historico das mudancas e intervencoes dos ultimos meses ate o evento: atualizacoes de software ou configuracao, trocas ou reparos de pecas, calibracoes, controles de qualidade periodicos e seus resultados, chamados abertos ao fabricante.
procedimento: n/a
espera_aceita: n/a

## P-01-5
tipo: ARTEFATO
destinatario: o registro do tratamento do paciente (prontuario de radioterapia e registros de verificacao do servico)
pedido: Fornecer, para as sessoes ja realizadas e para a sessao do evento, os parametros prescritos e entregues, qualquer dosimetria no paciente ou imagem de verificacao disponivel, as anotacoes do medico apos o exame e o estado clinico do paciente desde entao.
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
