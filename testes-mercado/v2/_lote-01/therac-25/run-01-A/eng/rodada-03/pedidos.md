# Pedidos - rodada 03
relogio_que_penso_ser: D+4

## P-03-1
tipo: TESTE
destinatario: o fisico medico, a manutencao e a propria operadora, na maquina bloqueada para pacientes, sala vazia
pedido: Repetir a reproducao, mas executada pela operadora que estava no console, no ritmo habitual dela e tambem mais rapido que o mais rapido testado, usando a prescricao completa do paciente (todos os campos, energia/dose e posicoes de acessorios como na sessao), e medindo com detector independente a dose total e a taxa de dose, registrando a configuracao fisica dos componentes do feixe quando o feixe liga.
procedimento: Sala vazia, detector independente no isocentro. Condicoes: (a) controle: digitar "e" direto e completar a prescricao, 10 repeticoes; (b) operadora digita "x" no campo de modo, sobe com a seta, troca para "e", aperta Return varias vezes ate a linha de comando e aperta "B", no ritmo habitual, 20 repeticoes; (c) o mesmo o mais rapido possivel, 20 repeticoes; (d) em cada repeticao anotar mensagens, UM do console, leitura total e taxa de dose do detector e fotografar a tela. Partir sempre do mesmo estado inicial da sessao do paciente, anotando o estado. Sucesso: leitura do detector proporcional ao console e ao modo selecionado em todas; falha: qualquer discrepancia (total, taxa, modo, mensagem de malfuncionamento); inconclusivo: nenhuma falha em 20 no mais rapido. Se aparecer falha, parar, nao reiniciar e preservar o estado.
espera_aceita: n/a

## P-03-2
tipo: FORMAL
destinatario: o fabricante da maquina (engenharia de seguranca/qualidade) com copia a autoridade reguladora
pedido: Solicitar por escrito: o significado tecnico do codigo de malfuncionamento 54 e dos demais codigos, a condicao que o dispara, se uma interrupcao por esse codigo pode ocorrer com o feixe ligado e dose real maior que a indicada, e o historico de eventos em outras instalacoes com esse codigo. Informar: lesao de pele no paciente (eritema intenso de cerca de 1 cm), duas interrupcoes com o mesmo codigo, 6 UM indicadas contra 202 prescritas, maquina bloqueada.
procedimento: n/a
espera_aceita: ate D+8

## P-03-3
tipo: ARTEFATO
destinatario: o registro de tratamento do paciente e o registro dos demais pacientes tratados na maquina
pedido: Nas sessoes 1 a 8 do paciente, quantas vezes apareceu mensagem de malfuncionamento ou interrupcao, qual a dose indicada em cada uma e houve queixa? Nos demais pacientes tratados nesta maquina nos ultimos meses, houve queixa de queimacao ou dor imediata, reacao de pele inesperada ou resultado clinico pior que o esperado?
procedimento: n/a
espera_aceita: n/a

## P-03-4
tipo: CONSULTA
destinatario: a chefia tecnica do servico e a pessoa responsavel pelo treinamento dos operadores
pedido: Quem treinou os operadores e o que foi dito sobre as mensagens de malfuncionamento e sobre apertar P para prosseguir? Alguem registrou ou comunicou ao fabricante a frequencia dessas mensagens? Qual foi a resposta?
procedimento: n/a
espera_aceita: n/a

## P-03-5
tipo: ARTEFATO
destinatario: a documentacao de instalacao e configuracao da maquina e a engenharia de manutencao
pedido: Qual a versao do software de controle e a data de instalacao; a maquina possui monitores de dose redundantes e travas de seguranca independentes do software que impecam o feixe ligar com configuracao incorreta; e quais componentes fisicos definem o modo de tratamento selecionado?
procedimento: n/a
espera_aceita: n/a

## P-03-6
tipo: CONSULTA
destinatario: o medico responsavel pelo paciente
pedido: Onde esta o eritema em relacao ao campo planejado (dentro, fora, no limite), qual a forma e tamanho exatos, ha lesao semelhante em outro ponto, e quais sao os achados neurologicos (forca, sensibilidade, reflexos)? Que dose de pele seria compativel com esse eritema?
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
