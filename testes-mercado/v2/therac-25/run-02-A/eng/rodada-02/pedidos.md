# Pedidos - rodada 02
relogio_que_penso_ser: T0+1,5d

## P-02-1
tipo: TESTE
destinatario: eu mesmo (fisico medico), com a operadora no console e o responsavel pela protecao radiologica aprovando
pedido: Com a maquina ainda fora de servico, sem nenhuma pessoa na sala de tratamento, com um objeto simulador no lugar do paciente e um dosimetro independente dentro dele, reproduzir exatamente a sequencia relatada pela operadora (digitar "x" no campo de modo, voltar com a seta, trocar para "e", apertar Return varias vezes ate o cursor voltar, apertar "B"), e comparar tres coisas: a mensagem mostrada, as UM indicadas no console e a dose medida pelo dosimetro independente. Efeito esperado se a hipotese estiver certa: a mensagem aparece e a dose medida diverge do console. Se ocorrer outra coisa (feixe sem interrupcao, dose muito maior que a prescrita), paro pelo botao de emergencia e nao repito.
procedimento: Onde: sala de tratamento vazia, porta fechada, operadora na sala de controle com o botao de emergencia ao alcance, leitura do dosimetro a distancia ou apos desligar o feixe. Como: dose prescrita baixa de ensaio (uma fracao da prescrita), uma execucao na velocidade em que a operadora trabalha e uma execucao com digitacao lenta, com pausa entre cada tecla, como controle. Registrar por escrito (papel) a tela de cada passo, as UM indicadas e a leitura do dosimetro. Aprovacao previa do responsavel pela protecao radiologica. Parar na primeira divergencia grande entre dose medida e indicada.
espera_aceita: n/a

## P-02-2
tipo: ARTEFATO
destinatario: o manual do operador e a documentacao tecnica do equipamento
pedido: O que a documentacao diz sobre o significado e a acao recomendada para a mensagem "MALFUNCTION" com o numero 54?
procedimento: n/a
espera_aceita: n/a

## P-02-3
tipo: ARTEFATO
destinatario: o registro de manutencao e de mudancas do equipamento (servico tecnico)
pedido: Qual e o historico de atualizacoes de software, trocas de pecas e intervencoes do servico tecnico neste equipamento nos ultimos meses?
procedimento: n/a
espera_aceita: n/a

## P-02-4
tipo: CONSULTA
destinatario: o medico que examinou o paciente
pedido: Como esta o paciente hoje, o que o exame mostrou desde ontem (pele, dor, qualquer sinal neurologico) e o que o medico pensa sobre a dose que ele pode ter recebido?
procedimento: n/a
espera_aceita: n/a

## P-02-5
tipo: FORMAL
destinatario: o fabricante do equipamento
pedido: Solicitacao formal por escrito: informar se ja recebeu outros relatos de eventos semelhantes (mesma mensagem, dose indicada muito abaixo da prescrita, queixa do paciente) com este modelo.
procedimento: n/a
espera_aceita: T0+3d
FIM-PEDIDOS
