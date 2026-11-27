# Pedidos - rodada 01
relogio_que_penso_ser: T0+0h

## P-01-1
tipo: ACAO
destinatario: equipe de segurança da informação e equipe de rede (quem administra os registros de rede e do servidor do site público)
pedido: Antes de qualquer bloqueio, preservar as evidências: fazer cópia imutável (com hash) dos registros de rede e dos registros do servidor do site público, suspender a rotação/descarte desses registros (ampliar a retenção) e iniciar captura de tráfego do endereço suspeito com destino ao site público. Efeito esperado: a prova fica protegida sem afetar o serviço. Se a cópia não puder ser feita rápido ou afetar o desempenho do site, me avisem e priorizem os registros do servidor do site e os de rede dos últimos dias.
procedimento: Copiar os registros existentes para armazenamento separado e somente leitura, registrar hash e hora da cópia; desligar a rotação automática; ligar captura de tráfego restrita ao endereço suspeito; informar quais períodos de registro existem hoje (data mais antiga disponível).
espera_aceita: n/a

## P-01-2
tipo: ACAO
destinatario: equipe de rede (responsável pelo ponto de entrada da rede do site público)
pedido: Depois da preservação (P-01-1), bloquear de forma reversível, somente para o site público, o endereço de origem suspeito, sem tirar o site do ar nem afetar os demais consumidores. Efeito esperado: cessam as respostas grandes para esse endereço. Se surgirem novos endereços com o mesmo padrão de requisição e respostas grandes, ou se consumidores legítimos forem afetados, não ampliar o bloqueio por conta própria: informar o padrão e o volume. Reversão: remover a regra de bloqueio.
procedimento: Criar regra de bloqueio apenas para esse endereço de origem e apenas para o site público; registrar hora de início; medir por 30 minutos depois do bloqueio (a) se ainda chegam requisições desse endereço, (b) se aparecem novos endereços de origem com requisições do mesmo tipo e respostas grandes, (c) se há queda de acessos legítimos; reportar os números.
espera_aceita: n/a

## P-01-3
tipo: ARTEFATO
destinatario: registros de rede e registros do servidor do site público (via equipe de segurança)
pedido: Histórico completo do endereço suspeito em tudo o que os registros cobrem: data/hora da primeira e da última aparição, quantidade de requisições por dia, o que foi requisitado (tipo de pedido, partes do site), tamanho das respostas e total de bytes enviados, e se há outros endereços com comportamento parecido ou ligados a ele. Incluir também o que o servidor do site fez em seguida: conexões do servidor do site para sistemas internos ou para fora na mesma janela.
procedimento: n/a
espera_aceita: n/a

## P-01-4
tipo: CONSULTA
destinatario: equipe/responsável que mantém a ferramenta de inspeção do briefing
pedido: Por que a ferramenta estava sem funcionar corretamente, desde quando exatamente (data/hora) e o que foi feito para reativá-la hoje? Alguém sabia que estava degradada, e havia alerta ou verificação periódica de que ela estava funcionando? O estado anterior à reativação foi guardado?
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
