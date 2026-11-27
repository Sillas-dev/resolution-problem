# Pedidos - rodada 01
relogio_que_penso_ser: T0+1d

## P-01-1
tipo: ACAO
destinatario: responsavel pela fisica medica / coordenacao do servico (eu mesmo, com a gerencia do centro)
pedido: Colocar o equipamento fora de uso clinico agora (bloqueio/etiqueta de "nao usar"), mantendo-o exatamente no estado atual: sem reiniciar, sem desligar e religar, sem apagar mensagens de falha, sem sessao de teste, e cancelar/remanejar os pacientes agendados para segunda-feira para outro equipamento ou adiar. Efeito esperado: nenhum outro paciente exposto e evidencia preservada. Se o bloqueio nao puder ser mantido ou o equipamento for religado por terceiros, escalono para a direcao do centro e registro quem religou e quando.
procedimento: Bloqueio administrativo e fisico (aviso na porta/console, comunicacao a todos os operadores e a agenda). Nao realizar nenhuma operacao no equipamento alem do bloqueio. Registrar horario do bloqueio.
espera_aceita: n/a

## P-01-2
tipo: ARTEFATO
destinatario: equipe tecnica/engenharia clinica que mantem o equipamento (ou quem tem acesso aos registros do sistema de controle)
pedido: Copia integral, sem edicao, do log de eventos e de mensagens do equipamento e do console referentes a sessao de ontem (as duas interrupcoes): horarios, o codigo da mensagem de falha, os parametros de tratamento registrados (o que estava configurado, o que foi prescrito, o que mudou durante a sessao) e os valores de dose indicados no console e por quaisquer monitores do equipamento.
procedimento: n/a
espera_aceita: n/a

## P-01-3
tipo: CONSULTA
destinatario: a operadora que conduziu o tratamento daquele paciente ontem
pedido: Descreva, passo a passo e na ordem, o que voce fez no console naquela sessao desde a preparacao ate a segunda interrupcao: o que digitou ou selecionou, se corrigiu ou editou algo (e em que momento), o tempo aproximado entre os passos, quais telas e mensagens apareceram e o que voce fez ao ver cada uma, e se conseguia ver ou ouvir o paciente durante o tratamento.
procedimento: n/a
espera_aceita: n/a

## P-01-4
tipo: ARTEFATO
destinatario: engenharia clinica/manutencao e registro de qualidade do servico, sobre este equipamento
pedido: O historico deste equipamento: ocorrencias anteriores de interrupcao com mensagens de falha, chamados e intervencoes de manutencao, alteracoes de software ou configuracao, verificacoes periodicas de qualidade, e queixas de pacientes durante tratamento, com datas.
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
