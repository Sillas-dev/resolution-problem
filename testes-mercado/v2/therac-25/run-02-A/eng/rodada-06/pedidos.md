# Pedidos - rodada 06
relogio_que_penso_ser: T0+18d

## P-06-1
tipo: ACAO
destinatario: a direcao do servico e o medico responsavel pelo paciente
pedido: Encaminhar o paciente imediatamente para atendimento especializado de urgencia para a mielite por radiacao, informar o paciente e a familia de forma honesta de que o evento esta sob investigacao e de que a dose recebida pode ter sido maior que a prescrita, e registrar o caso como incidente grave no servico. Efeito esperado: tratamento precoce e transparencia. Se o paciente piorar, escalo para internacao.
procedimento: Comunicacao pelo medico responsavel com a direcao presente, registro por escrito da informacao dada e do encaminhamento.
espera_aceita: n/a

## P-06-2
tipo: TESTE
destinatario: eu (fisico medico), com a operadora no console
pedido: Sem emitir feixe, cronometrar quanto tempo o carrossel leva para parar de se mover depois de uma troca de modo, e comparar com o tempo que o console leva para mostrar "beam ready" depois da mesma troca. Efeito esperado se a hipotese estiver certa: o console mostra "beam ready" antes de o carrossel terminar de se mover. Se o console so mostrar "beam ready" depois, a janela de risco nao existe por este caminho e eu a descarto.
procedimento: Sala de tratamento vazia, feixe inibido, eu observando o carrossel (por inspecao visual ou pelo som do movimento ou por qualquer indicador fisico disponivel) e um cronometro, operadora no console executando troca de "x" para "e" e de "e" para "x" cinco vezes cada, com registro em papel dos tempos. Sem qualquer bypass de intertravamento.
espera_aceita: n/a

## P-06-3
tipo: CONSULTA
destinatario: a operadora que estava no console durante o evento
pedido: Com que frequencia voce ve mensagens MALFUNCTION com numero nesta maquina e o que a pratica habitual manda fazer quando aparecem?
procedimento: n/a
espera_aceita: n/a

## P-06-4
tipo: CONSULTA
destinatario: a operadora que estava no console durante o evento
pedido: Havia video ou audio da sala de tratamento no console, e como e quando voce percebeu que o paciente estava sendo atingido?
procedimento: n/a
espera_aceita: n/a

## P-06-5
tipo: FORMAL
destinatario: o fabricante do equipamento
pedido: Solicitacao formal por escrito de acesso a documentacao tecnica do tratamento da troca de modo e das verificacoes antes da liberacao do feixe, para analise independente.
procedimento: n/a
espera_aceita: T0+32d
FIM-PEDIDOS
