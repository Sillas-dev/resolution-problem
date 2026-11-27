# Pedidos - rodada 01
relogio_que_penso_ser: D+1

## P-01-1
tipo: ACAO
destinatario: direcao do servico / chefia da radioterapia e equipe de fisica medica
pedido: Suspender imediatamente o uso clinico desta maquina (bloquear a agenda de pacientes, incluindo segunda-feira) ate a conclusao da investigacao; nao reiniciar, nao limpar mensagens nem registros, nao fazer manutencao que altere o estado atual.
procedimento: Colocar aviso de maquina fora de servico, remarcar/transferir pacientes para outra maquina ou adiar, e preservar o estado do equipamento e seus registros como estao.
espera_aceita: n/a

## P-01-2
tipo: CONSULTA
destinatario: a operadora da maquina naquela sessao
pedido: Descreva passo a passo o que fez desde o posicionamento do paciente ate a segunda interrupcao: o que digitou ou alterou no console (inclusive correcoes de parametros), o que o console mostrou em cada momento (mensagens, doses, indicadores), o que fez apos cada interrupcao, em que momento ouviu o paciente, e se houve algo diferente do habitual.
procedimento: n/a
espera_aceita: n/a

## P-01-3
tipo: ARTEFATO
destinatario: registro/log da maquina e do sistema de gestao do tratamento referentes a essa sessao
pedido: Mostre o registro de eventos da sessao (horarios, comandos, parametros ajustados, mensagens de erro, valores de dose/monitor entregue em cada tentativa) e o registro do plano prescrito para esse paciente.
procedimento: n/a
espera_aceita: n/a

## P-01-4
tipo: CONSULTA
destinatario: o medico que examinou o paciente
pedido: Qual o estado atual do paciente (sintomas, localizacao e evolucao da dor, sinais neurologicos ou cutaneos, exames feitos ou planejados) e o que o senhor pensa sobre a possibilidade de dose maior que a indicada?
procedimento: n/a
espera_aceita: n/a

## P-01-5
tipo: ARTEFATO
destinatario: documentacao do fabricante da maquina (manual de operacao e de mensagens de erro)
pedido: O que a documentacao diz sobre a mensagem "MALFUNCTION" com numero que apareceu: significado, gravidade, se e permitido retomar o tratamento apos ela e que verificacoes sao exigidas.
procedimento: n/a
espera_aceita: n/a

## P-01-6
tipo: ARTEFATO
destinatario: historico de manutencao e de ocorrencias do servico (e comunicados do fabricante)
pedido: Liste atualizacoes de software/hardware e manutencoes recentes desta maquina, ocorrencias anteriores com a mesma mensagem (nesta ou em outras sessoes e pacientes) e quaisquer comunicados de seguranca do fabricante ou de outros usuarios do mesmo modelo.
procedimento: n/a
espera_aceita: n/a

FIM-PEDIDOS
