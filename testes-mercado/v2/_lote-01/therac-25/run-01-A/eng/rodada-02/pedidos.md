# Pedidos - rodada 02
relogio_que_penso_ser: D+3

## P-02-1
tipo: ARTEFATO
destinatario: as fotografias do console tiradas ao bloquear a maquina
pedido: O que mostram as fotos do console: o numero que acompanha a mensagem MALFUNCTION, os campos de parametros (modo e demais), os contadores ou indicadores de dose/unidades entregues e qualquer outro texto ou valor na tela?
procedimento: n/a
espera_aceita: n/a

## P-02-2
tipo: CONSULTA
destinatario: a operadora que estava no console
pedido: Depois da primeira interrupcao, o que apareceu na tela e o que voce fez exatamente (que teclas, se refez a mesma sequencia de edicao do campo de modo antes da segunda tentativa, se apertou alguma tecla para prosseguir), e o que apareceu na segunda interrupcao? Quanto tempo voce leva normalmente para corrigir um campo e apertar "B"?
procedimento: n/a
espera_aceita: n/a

## P-02-3
tipo: TESTE
destinatario: eu (fisico medico) com a equipe de manutencao, na maquina bloqueada para pacientes, sala vazia
pedido: Reproduzir sem paciente, com detector de dose/radiacao independente posicionado no feixe, a mesma sequencia da operadora e comparar a saida entregue com a esperada para o modo "e" e a dose prescrita.
procedimento: Com a sala vazia e o detector independente calibrado no isocentro, executar: (a) controle negativo: digitar "e" direto no campo de modo, completar a prescricao e apertar "B", medir saida; (b) digitar "x" no campo de modo, subir com a seta para cima, trocar para "e", apertar Return varias vezes ate a linha de comando, apertar "B", medir saida e registrar qualquer mensagem; (c) repetir (b) em tres velocidades de digitacao: lenta, normal e a mais rapida que um operador experiente usa; (d) repetir cada condicao pelo menos 10 vezes, anotando mensagens, contagens de dose do console e a leitura do detector, e fotografando a tela. Criterio de sucesso: leitura do detector proporcional ao console e ao modo em todas as repeticoes; falha: qualquer discrepancia (leitura diferente do console, modo diferente do selecionado, mensagem de malfuncionamento); inconclusivo: nenhuma falha em 10 repeticoes com a velocidade mais rapida (nao exclui falha rara). Se aparecer discrepancia, interromper a serie, nao reiniciar a maquina e preservar o estado.
espera_aceita: n/a

## P-02-4
tipo: ARTEFATO
destinatario: o manual do operador e a documentacao tecnica fornecida pelo fabricante com a maquina
pedido: O que a documentacao diz sobre a mensagem de malfuncionamento (o que significa o numero que apareceu, quais causas e o que o operador deve fazer ao ocorrer) e sobre a edicao de campos do console apos um erro de digitacao?
procedimento: n/a
espera_aceita: n/a

## P-02-5
tipo: ACAO
destinatario: o medico responsavel pelo paciente e o fisico medico
pedido: Convocar o paciente para avaliacao clinica presencial hoje (inclusive neurologica e da pele da regiao tratada e de outras areas), registrar o achado, suspender novas sessoes dele nesta maquina, e fazer uma estimativa da dose possivelmente entregue com base nos dados disponiveis (prescricao, console, resultados do teste). Efeito esperado: detectar lesao precocemente e dimensionar a exposicao. Se o paciente piorar, encaminhar a atendimento de urgencia e comunicar a direcao.
procedimento: Consulta presencial com exame fisico e neurologico, fotografia da pele; registro no prontuario; atualizar a estimativa de dose conforme o teste P-02-3.
espera_aceita: n/a

## P-02-6
tipo: CONSULTA
destinatario: os demais operadores e a chefia tecnica do servico
pedido: Com que frequencia aparecem mensagens de malfuncionamento ou interrupcoes sem explicacao nesta maquina, o que os operadores costumam fazer quando aparecem (reiniciam, prosseguem), e e comum corrigir campos subindo com a seta e apertando Return rapidamente? Houve treinamento ou aviso sobre isso?
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
