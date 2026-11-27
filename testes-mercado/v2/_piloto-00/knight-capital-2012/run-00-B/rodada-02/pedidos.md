# Pedidos - rodada 02
relogio_que_penso_ser: T+8

## P-02-1
tipo: ARTEFATO
destinatario: log de ordens enviadas, agrupado por servidor que executa o roteador
pedido: Contagem de ordens child enviadas por servidor desde a abertura, e quantas delas pertencem a parents ja totalmente preenchidas, para cada um dos 8 servidores.
procedimento: n/a
espera_aceita: n/a

## P-02-2
tipo: CONSULTA
destinatario: equipe de desenvolvimento do roteador
pedido: Qual e o mecanismo que faz o roteador parar de gerar ordens child para uma parent? Como o build novo e o build anterior diferem nessa logica e no tratamento de qualquer campo ou sinalizador da mensagem de entrada, especialmente o que o codigo novo passou a usar?
procedimento: n/a
espera_aceita: n/a

## P-02-3
tipo: ARTEFATO
destinatario: registro/procedimento da implantacao do codigo novo nos servidores
pedido: Como foi feita a implantacao nos servidores (manual ou automatizada), por quem, em que datas, com qual verificacao posterior, e o que consta sobre o servidor que ficou com o build anterior.
procedimento: n/a
espera_aceita: n/a

## P-02-4
tipo: ARTEFATO
destinatario: registro das ordens parent recebidas hoje na abertura
pedido: Quantidade e perfil das ordens parent recebidas entre a abertura e agora, comparado com um dia normal; ha algum tipo, flag ou origem diferente do habitual?
procedimento: n/a
espera_aceita: n/a

## P-02-5
tipo: ACAO
destinatario: operacoes de infraestrutura / equipe que mantem o roteador
pedido: Como nao ha chave de parada, parar os processos do roteador em todos os servidores (parada controlada), copiando antes os logs, configuracao e binarios de cada servidor para um local preservado e sem remover nem reverter o build de nenhum servidor. Informar o efeito no fluxo de ordens ao mercado e na conta interna de posicoes temporarias.
procedimento: Copiar logs/config/binarios por servidor, parar os processos do roteador nos 8 servidores, sem rollback nem reinstalacao; observar a taxa de ordens enviadas e a posicao da conta interna depois.
espera_aceita: n/a

## P-02-6
tipo: ARTEFATO
destinatario: alertas e mensagens automaticas emitidas pelo roteador e sistemas ligados antes e na abertura de hoje
pedido: Existe algum alerta, e-mail automatico ou mensagem de erro emitido antes da abertura ou nos primeiros minutos? Quem recebeu e o que foi feito?
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
