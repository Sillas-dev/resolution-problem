# Pedidos - rodada 02
relogio_que_penso_ser: T+8 min

## P-02-1
tipo: ACAO
destinatario: Rede/infraestrutura e a equipe SMARS
pedido: Manter o servidor smars-08 isolado das bolsas, sem reiniciar, sem apagar logs nem estado, e religar as conexões somente dos outros sete servidores, de forma gradual (um ou dois por vez), com a razão de ordens child por parent de cada servidor acompanhada por quem opera o monitor.
procedimento: Religar um servidor por vez; observar por alguns minutos a razão child/parent e o ritmo de ordens enviadas de cada um. Efeito esperado: clientes e outras áreas voltam a ter roteamento e a razão fica no normal. Se qualquer servidor religado mostrar razão anormal, cortar de novo imediatamente e informar qual. Reversível: derrubar as sessões de novo.
espera_aceita: n/a

## P-02-2
tipo: CONSULTA
destinatario: a equipe SMARS
pedido: O que o servidor smars-08 tem de diferente dos outros sete (versão do software, arquivos, parâmetros, data de instalação, forma de configuração)?
procedimento: n/a
espera_aceita: n/a

## P-02-3
tipo: TESTE
destinatario: a equipe SMARS, usando acesso somente leitura aos oito servidores
pedido: Comparar o software implantado e os parâmetros de smars-08 com os dos outros sete.
procedimento: Em modo somente leitura, listar para cada um dos oito servidores os arquivos do software de roteamento (nome, data, tamanho, soma de verificação) e os parâmetros de configuração ativos; diferenciar smars-08 dos sete. Resultado esperado: se a causa for diferença de software ou configuração, smars-08 será o único com arquivos ou parâmetros diferentes; se forem idênticos, a hipótese de diferença entre servidores cai e investigo os dados de entrada.
espera_aceita: n/a

## P-02-4
tipo: ARTEFATO
destinatario: o log de smars-08
pedido: Para uma ordem parent de cliente que smars-08 recebeu na abertura: a sequência de ordens child enviadas (hora, ativo, quantidade, preço) e o motivo registrado de cada novo envio (por exemplo, o que o sistema entendia que ainda faltava executar).
procedimento: n/a
espera_aceita: n/a

## P-02-5
tipo: CONSULTA
destinatario: a equipe SMARS
pedido: Como foi feita a última implantação de software nos oito servidores: quando, por quem, se foi manual ou automática, passo a passo por servidor, e se houve verificação de que todos ficaram iguais.
procedimento: n/a
espera_aceita: n/a

## P-02-6
tipo: ARTEFATO
destinatario: caixas de mensagens automáticas (e-mails ou notificações) de qualquer sistema da firma
pedido: As mensagens automáticas de alerta ou erro geradas por qualquer sistema da firma desde antes da abertura até agora, ligadas ao roteador ou à conta interna de posições temporárias: hora, remetente, destinatários, e se alguém as leu ou agiu.
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
